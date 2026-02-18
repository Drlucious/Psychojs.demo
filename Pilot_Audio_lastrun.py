#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
This experiment was created using PsychoPy3 Experiment Builder (v2025.2.4),
    on February 14, 2026, at 09:25
If you publish work using this script the most relevant publication is:

    Peirce J, Gray JR, Simpson S, MacAskill M, Höchenberger R, Sogo H, Kastman E, Lindeløv JK. (2019) 
        PsychoPy2: Experiments in behavior made easy Behav Res 51: 195. 
        https://doi.org/10.3758/s13428-018-01193-y

"""

# --- Import packages ---
from psychopy import locale_setup
from psychopy import prefs
from psychopy import plugins
plugins.activatePlugins()
from psychopy import sound, gui, visual, core, data, event, logging, clock, colors, layout, hardware
from psychopy.tools import environmenttools
from psychopy.constants import (
    NOT_STARTED, STARTED, PLAYING, PAUSED, STOPPED, STOPPING, FINISHED, PRESSED, 
    RELEASED, FOREVER, priority
)

import numpy as np  # whole numpy lib is available, prepend 'np.'
from numpy import (sin, cos, tan, log, log10, pi, average,
                   sqrt, std, deg2rad, rad2deg, linspace, asarray)
from numpy.random import random, randint, normal, shuffle, choice as randchoice
import os  # handy system and path functions
import sys  # to get file system encoding

from psychopy.hardware import keyboard

# --- Setup global variables (available in all functions) ---
# create a device manager to handle hardware (keyboards, mice, mirophones, speakers, etc.)
deviceManager = hardware.DeviceManager()
# ensure that relative paths start from the same directory as this script
_thisDir = os.path.dirname(os.path.abspath(__file__))
# store info about the experiment session
psychopyVersion = '2025.2.4'
expName = 'Pilot_Audio'  # from the Builder filename that created this script
expVersion = ''
# a list of functions to run when the experiment ends (starts off blank)
runAtExit = []
# information about this experiment
expInfo = {
    'participant': f"{randint(0, 999999):06.0f}",
    'session': '001',
    'date|hid': data.getDateStr(),
    'expName|hid': expName,
    'expVersion|hid': expVersion,
    'psychopyVersion|hid': psychopyVersion,
}

# --- Define some variables which will change depending on pilot mode ---
'''
To run in pilot mode, either use the run/pilot toggle in Builder, Coder and Runner, 
or run the experiment with `--pilot` as an argument. To change what pilot 
#mode does, check out the 'Pilot mode' tab in preferences.
'''
# work out from system args whether we are running in pilot mode
PILOTING = core.setPilotModeFromArgs()
# start off with values from experiment settings
_fullScr = True
_winSize = (1024, 768)
# if in pilot mode, apply overrides according to preferences
if PILOTING:
    # force windowed mode
    if prefs.piloting['forceWindowed']:
        _fullScr = False
        # set window size
        _winSize = prefs.piloting['forcedWindowSize']
    # replace default participant ID
    if prefs.piloting['replaceParticipantID']:
        expInfo['participant'] = 'pilot'

def showExpInfoDlg(expInfo):
    """
    Show participant info dialog.
    Parameters
    ==========
    expInfo : dict
        Information about this experiment.
    
    Returns
    ==========
    dict
        Information about this experiment.
    """
    # show participant info dialog
    dlg = gui.DlgFromDict(
        dictionary=expInfo, sortKeys=False, title=expName, alwaysOnTop=True
    )
    if dlg.OK == False:
        core.quit()  # user pressed cancel
    # return expInfo
    return expInfo


def setupData(expInfo, dataDir=None):
    """
    Make an ExperimentHandler to handle trials and saving.
    
    Parameters
    ==========
    expInfo : dict
        Information about this experiment, created by the `setupExpInfo` function.
    dataDir : Path, str or None
        Folder to save the data to, leave as None to create a folder in the current directory.    
    Returns
    ==========
    psychopy.data.ExperimentHandler
        Handler object for this experiment, contains the data to save and information about 
        where to save it to.
    """
    # remove dialog-specific syntax from expInfo
    for key, val in expInfo.copy().items():
        newKey, _ = data.utils.parsePipeSyntax(key)
        expInfo[newKey] = expInfo.pop(key)
    
    # data file name stem = absolute path + name; later add .psyexp, .csv, .log, etc
    if dataDir is None:
        dataDir = _thisDir
    filename = u'data/%s_%s_%s' % (expInfo['participant'], expName, expInfo['date'])
    # make sure filename is relative to dataDir
    if os.path.isabs(filename):
        dataDir = os.path.commonprefix([dataDir, filename])
        filename = os.path.relpath(filename, dataDir)
    
    # an ExperimentHandler isn't essential but helps with data saving
    thisExp = data.ExperimentHandler(
        name=expName, version=expVersion,
        extraInfo=expInfo, runtimeInfo=None,
        originPath='C:\\PsychoJS\\Audio\\Pilot_Audio_lastrun.py',
        savePickle=True, saveWideText=True,
        dataFileName=dataDir + os.sep + filename, sortColumns='time'
    )
    thisExp.setPriority('thisRow.t', priority.CRITICAL)
    thisExp.setPriority('expName', priority.LOW)
    # return experiment handler
    return thisExp


def setupLogging(filename):
    """
    Setup a log file and tell it what level to log at.
    
    Parameters
    ==========
    filename : str or pathlib.Path
        Filename to save log file and data files as, doesn't need an extension.
    
    Returns
    ==========
    psychopy.logging.LogFile
        Text stream to receive inputs from the logging system.
    """
    # set how much information should be printed to the console / app
    if PILOTING:
        logging.console.setLevel(
            prefs.piloting['pilotConsoleLoggingLevel']
        )
    else:
        logging.console.setLevel('warning')
    # save a log file for detail verbose info
    logFile = logging.LogFile(filename+'.log')
    if PILOTING:
        logFile.setLevel(
            prefs.piloting['pilotLoggingLevel']
        )
    else:
        logFile.setLevel(
            logging.getLevel('info')
        )
    
    return logFile


def setupWindow(expInfo=None, win=None):
    """
    Setup the Window
    
    Parameters
    ==========
    expInfo : dict
        Information about this experiment, created by the `setupExpInfo` function.
    win : psychopy.visual.Window
        Window to setup - leave as None to create a new window.
    
    Returns
    ==========
    psychopy.visual.Window
        Window in which to run this experiment.
    """
    if PILOTING:
        logging.debug('Fullscreen settings ignored as running in pilot mode.')
    
    if win is None:
        # if not given a window to setup, make one
        win = visual.Window(
            size=_winSize, fullscr=_fullScr, screen=0,
            winType='pyglet', allowGUI=True, allowStencil=True,
            monitor='testMonitor', color=[0,0,0], colorSpace='rgb',
            backgroundImage='', backgroundFit='none',
            blendMode='avg', useFBO=True,
            units='height',
            checkTiming=False  # we're going to do this ourselves in a moment
        )
    else:
        # if we have a window, just set the attributes which are safe to set
        win.color = [0,0,0]
        win.colorSpace = 'rgb'
        win.backgroundImage = ''
        win.backgroundFit = 'none'
        win.units = 'height'
    if expInfo is not None:
        # get/measure frame rate if not already in expInfo
        if win._monitorFrameRate is None:
            win._monitorFrameRate = win.getActualFrameRate(infoMsg='Attempting to measure frame rate of screen, please wait...')
        expInfo['frameRate'] = win._monitorFrameRate
    win.hideMessage()
    if PILOTING:
        # show a visual indicator if we're in piloting mode
        if prefs.piloting['showPilotingIndicator']:
            win.showPilotingIndicator()
        # always show the mouse in piloting mode
        if prefs.piloting['forceMouseVisible']:
            win.mouseVisible = True
    
    return win


def setupDevices(expInfo, thisExp, win):
    """
    Setup whatever devices are available (mouse, keyboard, speaker, eyetracker, etc.) and add them to 
    the device manager (deviceManager)
    
    Parameters
    ==========
    expInfo : dict
        Information about this experiment, created by the `setupExpInfo` function.
    thisExp : psychopy.data.ExperimentHandler
        Handler object for this experiment, contains the data to save and information about 
        where to save it to.
    win : psychopy.visual.Window
        Window in which to run this experiment.
    Returns
    ==========
    bool
        True if completed successfully.
    """
    # --- Setup input devices ---
    ioConfig = {}
    ioSession = ioServer = eyetracker = None
    
    # store ioServer object in the device manager
    deviceManager.ioServer = ioServer
    
    # create a default keyboard (e.g. to check for escape)
    if deviceManager.getDevice('defaultKeyboard') is None:
        deviceManager.addDevice(
            deviceClass='keyboard', deviceName='defaultKeyboard', backend='ptb'
        )
    # initialize 'win'
    deviceManager.addDevice(
        deviceName='win',
        index=4.0,
        name='Speaker (Realtek(R) Audio)',
        deviceClass='psychopy.hardware.speaker.SpeakerDevice',
        resample=True,
        latencyClass=1,
    )
    # return True if completed successfully
    return True

def pauseExperiment(thisExp, win=None, timers=[], currentRoutine=None):
    """
    Pause this experiment, preventing the flow from advancing to the next routine until resumed.
    
    Parameters
    ==========
    thisExp : psychopy.data.ExperimentHandler
        Handler object for this experiment, contains the data to save and information about 
        where to save it to.
    win : psychopy.visual.Window
        Window for this experiment.
    timers : list, tuple
        List of timers to reset once pausing is finished.
    currentRoutine : psychopy.data.Routine
        Current Routine we are in at time of pausing, if any. This object tells PsychoPy what Components to pause/play/dispatch.
    """
    # if we are not paused, do nothing
    if thisExp.status != PAUSED:
        return
    
    # start a timer to figure out how long we're paused for
    pauseTimer = core.Clock()
    # pause any playback components
    if currentRoutine is not None:
        for comp in currentRoutine.getPlaybackComponents():
            comp.pause()
    # make sure we have a keyboard
    defaultKeyboard = deviceManager.getDevice('defaultKeyboard')
    if defaultKeyboard is None:
        defaultKeyboard = deviceManager.addKeyboard(
            deviceClass='keyboard',
            deviceName='defaultKeyboard',
            backend='PsychToolbox',
        )
    # run a while loop while we wait to unpause
    while thisExp.status == PAUSED:
        # check for quit (typically the Esc key)
        if defaultKeyboard.getKeys(keyList=['escape']):
            endExperiment(thisExp, win=win)
        # dispatch messages on response components
        if currentRoutine is not None:
            for comp in currentRoutine.getDispatchComponents():
                comp.device.dispatchMessages()
        # sleep 1ms so other threads can execute
        clock.time.sleep(0.001)
    # if stop was requested while paused, quit
    if thisExp.status == FINISHED:
        endExperiment(thisExp, win=win)
    # resume any playback components
    if currentRoutine is not None:
        for comp in currentRoutine.getPlaybackComponents():
            comp.play()
    # reset any timers
    for timer in timers:
        timer.addTime(-pauseTimer.getTime())


def run(expInfo, thisExp, win, globalClock=None, thisSession=None):
    """
    Run the experiment flow.
    
    Parameters
    ==========
    expInfo : dict
        Information about this experiment, created by the `setupExpInfo` function.
    thisExp : psychopy.data.ExperimentHandler
        Handler object for this experiment, contains the data to save and information about 
        where to save it to.
    psychopy.visual.Window
        Window in which to run this experiment.
    globalClock : psychopy.core.clock.Clock or None
        Clock to get global time from - supply None to make a new one.
    thisSession : psychopy.session.Session or None
        Handle of the Session object this experiment is being run from, if any.
    """
    # mark experiment as started
    thisExp.status = STARTED
    # update experiment info
    expInfo['date'] = data.getDateStr()
    expInfo['expName'] = expName
    expInfo['expVersion'] = expVersion
    expInfo['psychopyVersion'] = psychopyVersion
    # make sure window is set to foreground to prevent losing focus
    win.winHandle.activate()
    # make sure variables created by exec are available globally
    exec = environmenttools.setExecEnvironment(globals())
    # get device handles from dict of input devices
    ioServer = deviceManager.ioServer
    # get/create a default keyboard (e.g. to check for escape)
    defaultKeyboard = deviceManager.getDevice('defaultKeyboard')
    if defaultKeyboard is None:
        deviceManager.addDevice(
            deviceClass='keyboard', deviceName='defaultKeyboard', backend='PsychToolbox'
        )
    eyetracker = deviceManager.getDevice('eyetracker')
    # make sure we're running in the directory for this experiment
    os.chdir(_thisDir)
    # get filename from ExperimentHandler for convenience
    filename = thisExp.dataFileName
    frameTolerance = 0.001  # how close to onset before 'same' frame
    endExpNow = False  # flag for 'escape' or other condition => quit the exp
    # get frame duration from frame rate in expInfo
    if 'frameRate' in expInfo and expInfo['frameRate'] is not None:
        frameDur = 1.0 / round(expInfo['frameRate'])
    else:
        frameDur = 1.0 / 60.0  # could not measure, so guess
    
    # Start Code - component code to be run after the window creation
    
    # --- Initialize components for Routine "intro" ---
    intro_text = visual.TextStim(win=win, name='intro_text',
        text='\nWelcome to the task!\n\nYou will  hear beeps.\nEstimate how many there were.\nThen rate your confidence and make a decision.\n\nPress SPACE to continue.\n\n',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=0.0);
    key_resp = keyboard.Keyboard(deviceName='defaultKeyboard')
    
    # --- Initialize components for Routine "stimuli" ---
    # set audio backend
    sound.Sound.backend = 'ptb'
    audio = sound.Sound(
        'A', 
        secs=-1, 
        stereo=True, 
        hamming=False, 
        speaker='win',    name='audio'
    )
    audio.setVolume(1.0)
    
    # --- Initialize components for Routine "estimate" ---
    num_text = visual.TextStim(win=win, name='num_text',
        text=' Enter how many beeps you heard\n',
        font='Arial',
        pos=(0, 0.2), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color=(1.0000, 1.0000, 1.0000), colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=0.0);
    type_box = visual.TextBox2(
         win, text=None, placeholder='Type here...', font='Arial',
         ori=0.0, pos=(0, 0), draggable=False,      letterHeight=0.05,
         size=(0.5, 0.2), borderWidth=2.0,
         color=[-1,-1,-1], colorSpace='rgb',
         opacity=None,
         bold=False, italic=False,
         lineSpacing=1.0, speechPoint=None,
         padding=0.0, alignment='center',
         anchor='center', overflow='visible',
         fillColor=[0.5, 0.5, 0.5], borderColor=[-1,-1,-1],
         flipHoriz=False, flipVert=False, languageStyle='LTR',
         editable=True,
         name='type_box',
         depth=-1, autoLog=True,
    )
    mouse_1 = event.Mouse(win=win)
    x, y = [None, None]
    mouse_1.mouseClock = core.Clock()
    # Run 'Begin Experiment' code from code_1
    estimate_value = None
    mouse_1.clickReset() 
    type_box.text = ""
    
    next_btn = visual.Rect(
        win=win, name='next_btn',
        width=(0.5, 0.1)[0], height=(0.5, 0.1)[1],
        ori=0.0, pos=(0, -0.3), draggable=False, anchor='center',
        lineWidth=1.0,
        colorSpace='rgb', lineColor=[-1,-1,-1], fillColor=[1,-1,-1],
        opacity=None, depth=-4.0, interpolate=True)
    text_3 = visual.TextStim(win=win, name='text_3',
        text='Continue',
        font='Arial',
        pos=(0, -0.3), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-5.0);
    
    # --- Initialize components for Routine "confidence" ---
    rating = visual.TextStim(win=win, name='rating',
        text='How confident are you in your previous answer?\n\nChoose a rating and click continue\n',
        font='Arial',
        pos=(0, 0.2), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=0.0);
    slider = visual.Slider(win=win, name='slider',
        startValue=None, size=(1.2, 0.1), pos=(0, 0), units=win.units,
        labels=["Not confident ", "Slightly",  "Moderate",  "Confident",  "Very confident"], ticks=(1, 2, 3, 4, 5), granularity=1.0,
        style='rating', styleTweaks=[], opacity=None,
        labelColor=(1.0000, 1.0000, 1.0000), markerColor='Red', lineColor='White', colorSpace='rgb',
        font='Noto Sans', labelHeight=0.05,
        flip=False, ori=0.0, depth=-1, readOnly=False)
    mouse_2 = event.Mouse(win=win)
    x, y = [None, None]
    mouse_2.mouseClock = core.Clock()
    # Run 'Begin Experiment' code from code_2
    mouse_2.clickReset()
    
    confi_btn = visual.Rect(
        win=win, name='confi_btn',
        width=(0.5, 0.1)[0], height=(0.5, 0.1)[1],
        ori=0.0, pos=(0, -0.3), draggable=False, anchor='center',
        lineWidth=1.0,
        colorSpace='rgb', lineColor='white', fillColor=[1,-1,-1],
        opacity=None, depth=-4.0, interpolate=True)
    confi_text = visual.TextStim(win=win, name='confi_text',
        text='Continue',
        font='Arial',
        pos=(0, -0.3), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color=[1,1,1], colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-5.0);
    
    # --- Initialize components for Routine "decision" ---
    text_choice = visual.TextStim(win=win, name='text_choice',
        text='Make a final decision by clicking one choice',
        font='Arial',
        pos=(0, 0.2), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color=[-1,-1,-1], colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=0.0);
    mouse_3 = event.Mouse(win=win)
    x, y = [None, None]
    mouse_3.mouseClock = core.Clock()
    # Run 'Begin Experiment' code from code_3
    total_points = 0
    estimate_value = None
    true_val = None
    thresh = None
    earned_points = 0
    correct_response = 0
    choice_text = None
    abs_error = None
    
    left_box = visual.Rect(
        win=win, name='left_box',
        width=(0.2, 0.2)[0], height=(0.2, 0.2)[1],
        ori=0.0, pos=(-0.4, -0.2), draggable=False, anchor='center',
        lineWidth=1.0,
        colorSpace='rgb', lineColor='white', fillColor=[0.5, 0.5, 0.5],
        opacity=None, depth=-3.0, interpolate=True)
    right_box = visual.Rect(
        win=win, name='right_box',
        width=(0.2, 0.2)[0], height=(0.2, 0.2)[1],
        ori=0.0, pos=(0.4, -0.2), draggable=False, anchor='center',
        lineWidth=1.0,
        colorSpace='rgb', lineColor='white', fillColor=[0.5,0.5,0.5],
        opacity=None, depth=-4.0, interpolate=True)
    safe = visual.TextStim(win=win, name='safe',
        text='Safe (20 points)',
        font='Arial',
        pos=(-0.4, 0), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-5.0);
    risky = visual.TextStim(win=win, name='risky',
        text='Risky (80 or 0 points)',
        font='Arial',
        pos=(0.4, 0), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color=[1,1,1], colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-6.0);
    
    # --- Initialize components for Routine "feed" ---
    checkpoint = visual.TextStim(win=win, name='checkpoint',
        text=None,
        font='Arial',
        pos=(0, 0), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color=[1,1,1], colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=0.0);
    
    # --- Initialize components for Routine "debrief" ---
    text_2 = visual.TextStim(win=win, name='text_2',
        text='Thank you very much for taking part in this study!.\n\nThis is the end of the experiment\n\nWhat was the study about?\n\nNow that the study is over, we can tell you more about it. The aim of the study was to understand how people make decisions when estimating numbers under uncertainty, even when the information is presented through different senses (sight or hearing). During the experiment, you were shown sequences of dots or beeps and were asked to estimate the number of items presented with, rate your confidence and make choices between different choices for gaining points. Your responses help us learn more about how people make decisions in the face of uncertainty concerning the outcome of previous decisions.\n\nIf you have any questions about the research and wish to discuss them with the researchers, please use the following contact email: \n\nStudent Researcher: w19732972@westminster.ac.uk\nProject Supervisor: d.williams04@westminster.ac.uk\n\nThis session will end in a few seconds',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.032, wrapWidth=None, ori=0.0, 
        color=[1,1,1], colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=0.0);
    
    # create some handy timers
    
    # global clock to track the time since experiment started
    if globalClock is None:
        # create a clock if not given one
        globalClock = core.Clock()
    if isinstance(globalClock, str):
        # if given a string, make a clock accoridng to it
        if globalClock == 'float':
            # get timestamps as a simple value
            globalClock = core.Clock(format='float')
        elif globalClock == 'iso':
            # get timestamps in ISO format
            globalClock = core.Clock(format='%Y-%m-%d_%H:%M:%S.%f%z')
        else:
            # get timestamps in a custom format
            globalClock = core.Clock(format=globalClock)
    if ioServer is not None:
        ioServer.syncClock(globalClock)
    logging.setDefaultClock(globalClock)
    if eyetracker is not None:
        eyetracker.enableEventReporting()
    # routine timer to track time remaining of each (possibly non-slip) routine
    routineTimer = core.Clock()
    win.flip()  # flip window to reset last flip timer
    # store the exact time the global clock started
    expInfo['expStart'] = data.getDateStr(
        format='%Y-%m-%d %Hh%M.%S.%f %z', fractionalSecondDigits=6
    )
    
    # --- Prepare to start Routine "intro" ---
    # create an object to store info about Routine intro
    intro = data.Routine(
        name='intro',
        components=[intro_text, key_resp],
    )
    intro.status = NOT_STARTED
    continueRoutine = True
    # update component parameters for each repeat
    # create starting attributes for key_resp
    key_resp.keys = []
    key_resp.rt = []
    _key_resp_allKeys = []
    # store start times for intro
    intro.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
    intro.tStart = globalClock.getTime(format='float')
    intro.status = STARTED
    thisExp.addData('intro.started', intro.tStart)
    intro.maxDuration = None
    # keep track of which components have finished
    introComponents = intro.components
    for thisComponent in intro.components:
        thisComponent.tStart = None
        thisComponent.tStop = None
        thisComponent.tStartRefresh = None
        thisComponent.tStopRefresh = None
        if hasattr(thisComponent, 'status'):
            thisComponent.status = NOT_STARTED
    # reset timers
    t = 0
    _timeToFirstFrame = win.getFutureFlipTime(clock="now")
    frameN = -1
    
    # --- Run Routine "intro" ---
    thisExp.currentRoutine = intro
    intro.forceEnded = routineForceEnded = not continueRoutine
    while continueRoutine:
        # get current time
        t = routineTimer.getTime()
        tThisFlip = win.getFutureFlipTime(clock=routineTimer)
        tThisFlipGlobal = win.getFutureFlipTime(clock=None)
        frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
        # update/draw components on each frame
        
        # *intro_text* updates
        
        # if intro_text is starting this frame...
        if intro_text.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            intro_text.frameNStart = frameN  # exact frame index
            intro_text.tStart = t  # local t and not account for scr refresh
            intro_text.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(intro_text, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'intro_text.started')
            # update status
            intro_text.status = STARTED
            intro_text.setAutoDraw(True)
        
        # if intro_text is active this frame...
        if intro_text.status == STARTED:
            # update params
            pass
        
        # *key_resp* updates
        waitOnFlip = False
        
        # if key_resp is starting this frame...
        if key_resp.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            key_resp.frameNStart = frameN  # exact frame index
            key_resp.tStart = t  # local t and not account for scr refresh
            key_resp.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(key_resp, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'key_resp.started')
            # update status
            key_resp.status = STARTED
            # keyboard checking is just starting
            waitOnFlip = True
            win.callOnFlip(key_resp.clock.reset)  # t=0 on next screen flip
            win.callOnFlip(key_resp.clearEvents, eventType='keyboard')  # clear events on next screen flip
        if key_resp.status == STARTED and not waitOnFlip:
            theseKeys = key_resp.getKeys(keyList=['y','n','left','right','space'], ignoreKeys=["escape"], waitRelease=False)
            _key_resp_allKeys.extend(theseKeys)
            if len(_key_resp_allKeys):
                key_resp.keys = _key_resp_allKeys[-1].name  # just the last key pressed
                key_resp.rt = _key_resp_allKeys[-1].rt
                key_resp.duration = _key_resp_allKeys[-1].duration
                # a response ends the routine
                continueRoutine = False
        
        # check for quit (typically the Esc key)
        if defaultKeyboard.getKeys(keyList=["escape"]):
            thisExp.status = FINISHED
        if thisExp.status == FINISHED or endExpNow:
            endExperiment(thisExp, win=win)
            return
        # pause experiment here if requested
        if thisExp.status == PAUSED:
            pauseExperiment(
                thisExp=thisExp, 
                win=win, 
                timers=[routineTimer, globalClock], 
                currentRoutine=intro,
            )
            # skip the frame we paused on
            continue
        
        # has a Component requested the Routine to end?
        if not continueRoutine:
            intro.forceEnded = routineForceEnded = True
        # has the Routine been forcibly ended?
        if intro.forceEnded or routineForceEnded:
            break
        # has every Component finished?
        continueRoutine = False
        for thisComponent in intro.components:
            if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                continueRoutine = True
                break  # at least one component has not yet finished
        
        # refresh the screen
        if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
            win.flip()
    
    # --- Ending Routine "intro" ---
    for thisComponent in intro.components:
        if hasattr(thisComponent, "setAutoDraw"):
            thisComponent.setAutoDraw(False)
    # store stop times for intro
    intro.tStop = globalClock.getTime(format='float')
    intro.tStopRefresh = tThisFlipGlobal
    thisExp.addData('intro.stopped', intro.tStop)
    # check responses
    if key_resp.keys in ['', [], None]:  # No response was made
        key_resp.keys = None
    thisExp.addData('key_resp.keys',key_resp.keys)
    if key_resp.keys != None:  # we had a response
        thisExp.addData('key_resp.rt', key_resp.rt)
        thisExp.addData('key_resp.duration', key_resp.duration)
    thisExp.nextEntry()
    # the Routine "intro" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset()
    
    # set up handler to look after randomisation of conditions etc
    trials = data.TrialHandler2(
        name='trials',
        nReps=1.0, 
        method='sequential', 
        extraInfo=expInfo, 
        originPath=-1, 
        trialList=data.importConditions('audio_condition.xlsx'), 
        seed=12345, 
        isTrials=True, 
    )
    thisExp.addLoop(trials)  # add the loop to the experiment
    thisTrial = trials.trialList[0]  # so we can initialise stimuli with some values
    # abbreviate parameter names if possible (e.g. rgb = thisTrial.rgb)
    if thisTrial != None:
        for paramName in thisTrial:
            globals()[paramName] = thisTrial[paramName]
    if thisSession is not None:
        # if running in a Session with a Liaison client, send data up to now
        thisSession.sendExperimentData()
    
    for thisTrial in trials:
        trials.status = STARTED
        if hasattr(thisTrial, 'status'):
            thisTrial.status = STARTED
        currentLoop = trials
        thisExp.timestampOnFlip(win, 'thisRow.t', format=globalClock.format)
        if thisSession is not None:
            # if running in a Session with a Liaison client, send data up to now
            thisSession.sendExperimentData()
        # abbreviate parameter names if possible (e.g. rgb = thisTrial.rgb)
        if thisTrial != None:
            for paramName in thisTrial:
                globals()[paramName] = thisTrial[paramName]
        
        # --- Prepare to start Routine "stimuli" ---
        # create an object to store info about Routine stimuli
        stimuli = data.Routine(
            name='stimuli',
            components=[audio],
        )
        stimuli.status = NOT_STARTED
        continueRoutine = True
        # update component parameters for each repeat
        audio.setSound(sound_file, hamming=False)
        audio.setVolume(1.0, log=False)
        audio.seek(0)
        # store start times for stimuli
        stimuli.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
        stimuli.tStart = globalClock.getTime(format='float')
        stimuli.status = STARTED
        thisExp.addData('stimuli.started', stimuli.tStart)
        stimuli.maxDuration = None
        # keep track of which components have finished
        stimuliComponents = stimuli.components
        for thisComponent in stimuli.components:
            thisComponent.tStart = None
            thisComponent.tStop = None
            thisComponent.tStartRefresh = None
            thisComponent.tStopRefresh = None
            if hasattr(thisComponent, 'status'):
                thisComponent.status = NOT_STARTED
        # reset timers
        t = 0
        _timeToFirstFrame = win.getFutureFlipTime(clock="now")
        frameN = -1
        
        # --- Run Routine "stimuli" ---
        thisExp.currentRoutine = stimuli
        stimuli.forceEnded = routineForceEnded = not continueRoutine
        while continueRoutine:
            # if trial has changed, end Routine now
            if hasattr(thisTrial, 'status') and thisTrial.status == STOPPING:
                continueRoutine = False
            # get current time
            t = routineTimer.getTime()
            tThisFlip = win.getFutureFlipTime(clock=routineTimer)
            tThisFlipGlobal = win.getFutureFlipTime(clock=None)
            frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
            # update/draw components on each frame
            
            # *audio* updates
            
            # if audio is starting this frame...
            if audio.status == NOT_STARTED and tThisFlip >= 0.1-frameTolerance:
                # keep track of start time/frame for later
                audio.frameNStart = frameN  # exact frame index
                audio.tStart = t  # local t and not account for scr refresh
                audio.tStartRefresh = tThisFlipGlobal  # on global time
                # add timestamp to datafile
                thisExp.addData('audio.started', tThisFlipGlobal)
                # update status
                audio.status = STARTED
                audio.play(when=win)  # sync with win flip
            
            # if audio is stopping this frame...
            if audio.status == STARTED:
                if bool(False) or audio.isFinished:
                    # keep track of stop time/frame for later
                    audio.tStop = t  # not accounting for scr refresh
                    audio.tStopRefresh = tThisFlipGlobal  # on global time
                    audio.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'audio.stopped')
                    # update status
                    audio.status = FINISHED
                    audio.stop()
                    # audio has finished playback, so force end Routine
                    continueRoutine = False
            
            # check for quit (typically the Esc key)
            if defaultKeyboard.getKeys(keyList=["escape"]):
                thisExp.status = FINISHED
            if thisExp.status == FINISHED or endExpNow:
                endExperiment(thisExp, win=win)
                return
            # pause experiment here if requested
            if thisExp.status == PAUSED:
                pauseExperiment(
                    thisExp=thisExp, 
                    win=win, 
                    timers=[routineTimer, globalClock], 
                    currentRoutine=stimuli,
                )
                # skip the frame we paused on
                continue
            
            # has a Component requested the Routine to end?
            if not continueRoutine:
                stimuli.forceEnded = routineForceEnded = True
            # has the Routine been forcibly ended?
            if stimuli.forceEnded or routineForceEnded:
                break
            # has every Component finished?
            continueRoutine = False
            for thisComponent in stimuli.components:
                if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                    continueRoutine = True
                    break  # at least one component has not yet finished
            
            # refresh the screen
            if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                win.flip()
        
        # --- Ending Routine "stimuli" ---
        for thisComponent in stimuli.components:
            if hasattr(thisComponent, "setAutoDraw"):
                thisComponent.setAutoDraw(False)
        # store stop times for stimuli
        stimuli.tStop = globalClock.getTime(format='float')
        stimuli.tStopRefresh = tThisFlipGlobal
        thisExp.addData('stimuli.stopped', stimuli.tStop)
        # the Routine "stimuli" was not non-slip safe, so reset the non-slip timer
        routineTimer.reset()
        
        # --- Prepare to start Routine "estimate" ---
        # create an object to store info about Routine estimate
        estimate = data.Routine(
            name='estimate',
            components=[num_text, type_box, mouse_1, next_btn, text_3],
        )
        estimate.status = NOT_STARTED
        continueRoutine = True
        # update component parameters for each repeat
        type_box.reset()
        # setup some python lists for storing info about the mouse_1
        mouse_1.x = []
        mouse_1.y = []
        mouse_1.leftButton = []
        mouse_1.midButton = []
        mouse_1.rightButton = []
        mouse_1.time = []
        mouse_1.clicked_name = []
        gotValidClick = False  # until a click is received
        # store start times for estimate
        estimate.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
        estimate.tStart = globalClock.getTime(format='float')
        estimate.status = STARTED
        thisExp.addData('estimate.started', estimate.tStart)
        estimate.maxDuration = None
        # keep track of which components have finished
        estimateComponents = estimate.components
        for thisComponent in estimate.components:
            thisComponent.tStart = None
            thisComponent.tStop = None
            thisComponent.tStartRefresh = None
            thisComponent.tStopRefresh = None
            if hasattr(thisComponent, 'status'):
                thisComponent.status = NOT_STARTED
        # reset timers
        t = 0
        _timeToFirstFrame = win.getFutureFlipTime(clock="now")
        frameN = -1
        
        # --- Run Routine "estimate" ---
        thisExp.currentRoutine = estimate
        estimate.forceEnded = routineForceEnded = not continueRoutine
        while continueRoutine:
            # if trial has changed, end Routine now
            if hasattr(thisTrial, 'status') and thisTrial.status == STOPPING:
                continueRoutine = False
            # get current time
            t = routineTimer.getTime()
            tThisFlip = win.getFutureFlipTime(clock=routineTimer)
            tThisFlipGlobal = win.getFutureFlipTime(clock=None)
            frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
            # update/draw components on each frame
            
            # *num_text* updates
            
            # if num_text is starting this frame...
            if num_text.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                num_text.frameNStart = frameN  # exact frame index
                num_text.tStart = t  # local t and not account for scr refresh
                num_text.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(num_text, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'num_text.started')
                # update status
                num_text.status = STARTED
                num_text.setAutoDraw(True)
            
            # if num_text is active this frame...
            if num_text.status == STARTED:
                # update params
                pass
            
            # *type_box* updates
            
            # if type_box is starting this frame...
            if type_box.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                type_box.frameNStart = frameN  # exact frame index
                type_box.tStart = t  # local t and not account for scr refresh
                type_box.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(type_box, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'type_box.started')
                # update status
                type_box.status = STARTED
                type_box.setAutoDraw(True)
            
            # if type_box is active this frame...
            if type_box.status == STARTED:
                # update params
                pass
            # *mouse_1* updates
            
            # if mouse_1 is starting this frame...
            if mouse_1.status == NOT_STARTED and t >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                mouse_1.frameNStart = frameN  # exact frame index
                mouse_1.tStart = t  # local t and not account for scr refresh
                mouse_1.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(mouse_1, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.addData('mouse_1.started', t)
                # update status
                mouse_1.status = STARTED
                mouse_1.mouseClock.reset()
                prevButtonState = mouse_1.getPressed()  # if button is down already this ISN'T a new click
            if mouse_1.status == STARTED:  # only update if started and not finished!
                buttons = mouse_1.getPressed()
                if buttons != prevButtonState:  # button state changed?
                    prevButtonState = buttons
                    if sum(buttons) > 0:  # state changed to a new click
                        # check if the mouse was inside our 'clickable' objects
                        gotValidClick = False
                        clickableList = environmenttools.getFromNames(next_btn, namespace=locals())
                        for obj in clickableList:
                            # is this object clicked on?
                            if obj.contains(mouse_1):
                                gotValidClick = True
                                mouse_1.clicked_name.append(obj.name)
                        if not gotValidClick:
                            mouse_1.clicked_name.append(None)
                        x, y = mouse_1.getPos()
                        mouse_1.x.append(float(x))
                        mouse_1.y.append(float(y))
                        buttons = mouse_1.getPressed()
                        mouse_1.leftButton.append(buttons[0])
                        mouse_1.midButton.append(buttons[1])
                        mouse_1.rightButton.append(buttons[2])
                        mouse_1.time.append(mouse_1.mouseClock.getTime())
                        if gotValidClick:
                            continueRoutine = False  # end routine on response
            # Run 'Each Frame' code from code_1
            if mouse_1.clicked_name:
                if 'next_btn' in mouse_1.clicked_name:
                    if type_box.text != "":
                        continueRoutine = False
            
            
            # *next_btn* updates
            
            # if next_btn is starting this frame...
            if next_btn.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                next_btn.frameNStart = frameN  # exact frame index
                next_btn.tStart = t  # local t and not account for scr refresh
                next_btn.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(next_btn, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'next_btn.started')
                # update status
                next_btn.status = STARTED
                next_btn.setAutoDraw(True)
            
            # if next_btn is active this frame...
            if next_btn.status == STARTED:
                # update params
                pass
            
            # *text_3* updates
            
            # if text_3 is starting this frame...
            if text_3.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                text_3.frameNStart = frameN  # exact frame index
                text_3.tStart = t  # local t and not account for scr refresh
                text_3.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(text_3, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'text_3.started')
                # update status
                text_3.status = STARTED
                text_3.setAutoDraw(True)
            
            # if text_3 is active this frame...
            if text_3.status == STARTED:
                # update params
                pass
            
            # check for quit (typically the Esc key)
            if defaultKeyboard.getKeys(keyList=["escape"]):
                thisExp.status = FINISHED
            if thisExp.status == FINISHED or endExpNow:
                endExperiment(thisExp, win=win)
                return
            # pause experiment here if requested
            if thisExp.status == PAUSED:
                pauseExperiment(
                    thisExp=thisExp, 
                    win=win, 
                    timers=[routineTimer, globalClock], 
                    currentRoutine=estimate,
                )
                # skip the frame we paused on
                continue
            
            # has a Component requested the Routine to end?
            if not continueRoutine:
                estimate.forceEnded = routineForceEnded = True
            # has the Routine been forcibly ended?
            if estimate.forceEnded or routineForceEnded:
                break
            # has every Component finished?
            continueRoutine = False
            for thisComponent in estimate.components:
                if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                    continueRoutine = True
                    break  # at least one component has not yet finished
            
            # refresh the screen
            if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                win.flip()
        
        # --- Ending Routine "estimate" ---
        for thisComponent in estimate.components:
            if hasattr(thisComponent, "setAutoDraw"):
                thisComponent.setAutoDraw(False)
        # store stop times for estimate
        estimate.tStop = globalClock.getTime(format='float')
        estimate.tStopRefresh = tThisFlipGlobal
        thisExp.addData('estimate.stopped', estimate.tStop)
        trials.addData('type_box.text',type_box.text)
        # store data for trials (TrialHandler)
        trials.addData('mouse_1.x', mouse_1.x)
        trials.addData('mouse_1.y', mouse_1.y)
        trials.addData('mouse_1.leftButton', mouse_1.leftButton)
        trials.addData('mouse_1.midButton', mouse_1.midButton)
        trials.addData('mouse_1.rightButton', mouse_1.rightButton)
        trials.addData('mouse_1.time', mouse_1.time)
        trials.addData('mouse_1.clicked_name', mouse_1.clicked_name)
        # Run 'End Routine' code from code_1
        estimate_value = int(type_box.text)
        thisExp.addData("estimate_raw", type_box.text)
        
        
        # the Routine "estimate" was not non-slip safe, so reset the non-slip timer
        routineTimer.reset()
        
        # --- Prepare to start Routine "confidence" ---
        # create an object to store info about Routine confidence
        confidence = data.Routine(
            name='confidence',
            components=[rating, slider, mouse_2, confi_btn, confi_text],
        )
        confidence.status = NOT_STARTED
        continueRoutine = True
        # update component parameters for each repeat
        slider.reset()
        # setup some python lists for storing info about the mouse_2
        mouse_2.x = []
        mouse_2.y = []
        mouse_2.leftButton = []
        mouse_2.midButton = []
        mouse_2.rightButton = []
        mouse_2.time = []
        mouse_2.clicked_name = []
        gotValidClick = False  # until a click is received
        # store start times for confidence
        confidence.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
        confidence.tStart = globalClock.getTime(format='float')
        confidence.status = STARTED
        thisExp.addData('confidence.started', confidence.tStart)
        confidence.maxDuration = None
        # keep track of which components have finished
        confidenceComponents = confidence.components
        for thisComponent in confidence.components:
            thisComponent.tStart = None
            thisComponent.tStop = None
            thisComponent.tStartRefresh = None
            thisComponent.tStopRefresh = None
            if hasattr(thisComponent, 'status'):
                thisComponent.status = NOT_STARTED
        # reset timers
        t = 0
        _timeToFirstFrame = win.getFutureFlipTime(clock="now")
        frameN = -1
        
        # --- Run Routine "confidence" ---
        thisExp.currentRoutine = confidence
        confidence.forceEnded = routineForceEnded = not continueRoutine
        while continueRoutine:
            # if trial has changed, end Routine now
            if hasattr(thisTrial, 'status') and thisTrial.status == STOPPING:
                continueRoutine = False
            # get current time
            t = routineTimer.getTime()
            tThisFlip = win.getFutureFlipTime(clock=routineTimer)
            tThisFlipGlobal = win.getFutureFlipTime(clock=None)
            frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
            # update/draw components on each frame
            
            # *rating* updates
            
            # if rating is starting this frame...
            if rating.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                rating.frameNStart = frameN  # exact frame index
                rating.tStart = t  # local t and not account for scr refresh
                rating.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(rating, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'rating.started')
                # update status
                rating.status = STARTED
                rating.setAutoDraw(True)
            
            # if rating is active this frame...
            if rating.status == STARTED:
                # update params
                pass
            
            # *slider* updates
            
            # if slider is starting this frame...
            if slider.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                slider.frameNStart = frameN  # exact frame index
                slider.tStart = t  # local t and not account for scr refresh
                slider.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(slider, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'slider.started')
                # update status
                slider.status = STARTED
                slider.setAutoDraw(True)
            
            # if slider is active this frame...
            if slider.status == STARTED:
                # update params
                pass
            # *mouse_2* updates
            
            # if mouse_2 is starting this frame...
            if mouse_2.status == NOT_STARTED and t >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                mouse_2.frameNStart = frameN  # exact frame index
                mouse_2.tStart = t  # local t and not account for scr refresh
                mouse_2.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(mouse_2, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.addData('mouse_2.started', t)
                # update status
                mouse_2.status = STARTED
                mouse_2.mouseClock.reset()
                prevButtonState = mouse_2.getPressed()  # if button is down already this ISN'T a new click
            if mouse_2.status == STARTED:  # only update if started and not finished!
                buttons = mouse_2.getPressed()
                if buttons != prevButtonState:  # button state changed?
                    prevButtonState = buttons
                    if sum(buttons) > 0:  # state changed to a new click
                        # check if the mouse was inside our 'clickable' objects
                        gotValidClick = False
                        clickableList = environmenttools.getFromNames(confi_btn, namespace=locals())
                        for obj in clickableList:
                            # is this object clicked on?
                            if obj.contains(mouse_2):
                                gotValidClick = True
                                mouse_2.clicked_name.append(obj.name)
                        if not gotValidClick:
                            mouse_2.clicked_name.append(None)
                        x, y = mouse_2.getPos()
                        mouse_2.x.append(float(x))
                        mouse_2.y.append(float(y))
                        buttons = mouse_2.getPressed()
                        mouse_2.leftButton.append(buttons[0])
                        mouse_2.midButton.append(buttons[1])
                        mouse_2.rightButton.append(buttons[2])
                        mouse_2.time.append(mouse_2.mouseClock.getTime())
                        if gotValidClick:
                            continueRoutine = False  # end routine on response
            # Run 'Each Frame' code from code_2
            if 'confi_btn' in mouse_2.clicked_name:
                if slider.rating is not None:
                         continueRoutine = False
            
            
            
            
            
            
            
            # *confi_btn* updates
            
            # if confi_btn is starting this frame...
            if confi_btn.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                confi_btn.frameNStart = frameN  # exact frame index
                confi_btn.tStart = t  # local t and not account for scr refresh
                confi_btn.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(confi_btn, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'confi_btn.started')
                # update status
                confi_btn.status = STARTED
                confi_btn.setAutoDraw(True)
            
            # if confi_btn is active this frame...
            if confi_btn.status == STARTED:
                # update params
                pass
            
            # *confi_text* updates
            
            # if confi_text is starting this frame...
            if confi_text.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                confi_text.frameNStart = frameN  # exact frame index
                confi_text.tStart = t  # local t and not account for scr refresh
                confi_text.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(confi_text, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'confi_text.started')
                # update status
                confi_text.status = STARTED
                confi_text.setAutoDraw(True)
            
            # if confi_text is active this frame...
            if confi_text.status == STARTED:
                # update params
                pass
            
            # check for quit (typically the Esc key)
            if defaultKeyboard.getKeys(keyList=["escape"]):
                thisExp.status = FINISHED
            if thisExp.status == FINISHED or endExpNow:
                endExperiment(thisExp, win=win)
                return
            # pause experiment here if requested
            if thisExp.status == PAUSED:
                pauseExperiment(
                    thisExp=thisExp, 
                    win=win, 
                    timers=[routineTimer, globalClock], 
                    currentRoutine=confidence,
                )
                # skip the frame we paused on
                continue
            
            # has a Component requested the Routine to end?
            if not continueRoutine:
                confidence.forceEnded = routineForceEnded = True
            # has the Routine been forcibly ended?
            if confidence.forceEnded or routineForceEnded:
                break
            # has every Component finished?
            continueRoutine = False
            for thisComponent in confidence.components:
                if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                    continueRoutine = True
                    break  # at least one component has not yet finished
            
            # refresh the screen
            if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                win.flip()
        
        # --- Ending Routine "confidence" ---
        for thisComponent in confidence.components:
            if hasattr(thisComponent, "setAutoDraw"):
                thisComponent.setAutoDraw(False)
        # store stop times for confidence
        confidence.tStop = globalClock.getTime(format='float')
        confidence.tStopRefresh = tThisFlipGlobal
        thisExp.addData('confidence.stopped', confidence.tStop)
        trials.addData('slider.response', slider.getRating())
        trials.addData('slider.rt', slider.getRT())
        # store data for trials (TrialHandler)
        trials.addData('mouse_2.x', mouse_2.x)
        trials.addData('mouse_2.y', mouse_2.y)
        trials.addData('mouse_2.leftButton', mouse_2.leftButton)
        trials.addData('mouse_2.midButton', mouse_2.midButton)
        trials.addData('mouse_2.rightButton', mouse_2.rightButton)
        trials.addData('mouse_2.time', mouse_2.time)
        trials.addData('mouse_2.clicked_name', mouse_2.clicked_name)
        # Run 'End Routine' code from code_2
        conf_rating = slider.getRating()
        thisExp.addData("confidence", conf_rating)
        
        # the Routine "confidence" was not non-slip safe, so reset the non-slip timer
        routineTimer.reset()
        
        # --- Prepare to start Routine "decision" ---
        # create an object to store info about Routine decision
        decision = data.Routine(
            name='decision',
            components=[text_choice, mouse_3, left_box, right_box, safe, risky],
        )
        decision.status = NOT_STARTED
        continueRoutine = True
        # update component parameters for each repeat
        # setup some python lists for storing info about the mouse_3
        mouse_3.x = []
        mouse_3.y = []
        mouse_3.leftButton = []
        mouse_3.midButton = []
        mouse_3.rightButton = []
        mouse_3.time = []
        mouse_3.clicked_name = []
        gotValidClick = False  # until a click is received
        # store start times for decision
        decision.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
        decision.tStart = globalClock.getTime(format='float')
        decision.status = STARTED
        thisExp.addData('decision.started', decision.tStart)
        decision.maxDuration = None
        # keep track of which components have finished
        decisionComponents = decision.components
        for thisComponent in decision.components:
            thisComponent.tStart = None
            thisComponent.tStop = None
            thisComponent.tStartRefresh = None
            thisComponent.tStopRefresh = None
            if hasattr(thisComponent, 'status'):
                thisComponent.status = NOT_STARTED
        # reset timers
        t = 0
        _timeToFirstFrame = win.getFutureFlipTime(clock="now")
        frameN = -1
        
        # --- Run Routine "decision" ---
        thisExp.currentRoutine = decision
        decision.forceEnded = routineForceEnded = not continueRoutine
        while continueRoutine:
            # if trial has changed, end Routine now
            if hasattr(thisTrial, 'status') and thisTrial.status == STOPPING:
                continueRoutine = False
            # get current time
            t = routineTimer.getTime()
            tThisFlip = win.getFutureFlipTime(clock=routineTimer)
            tThisFlipGlobal = win.getFutureFlipTime(clock=None)
            frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
            # update/draw components on each frame
            
            # *text_choice* updates
            
            # if text_choice is starting this frame...
            if text_choice.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                text_choice.frameNStart = frameN  # exact frame index
                text_choice.tStart = t  # local t and not account for scr refresh
                text_choice.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(text_choice, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'text_choice.started')
                # update status
                text_choice.status = STARTED
                text_choice.setAutoDraw(True)
            
            # if text_choice is active this frame...
            if text_choice.status == STARTED:
                # update params
                pass
            # *mouse_3* updates
            
            # if mouse_3 is starting this frame...
            if mouse_3.status == NOT_STARTED and t >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                mouse_3.frameNStart = frameN  # exact frame index
                mouse_3.tStart = t  # local t and not account for scr refresh
                mouse_3.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(mouse_3, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.addData('mouse_3.started', t)
                # update status
                mouse_3.status = STARTED
                mouse_3.mouseClock.reset()
                prevButtonState = mouse_3.getPressed()  # if button is down already this ISN'T a new click
            if mouse_3.status == STARTED:  # only update if started and not finished!
                buttons = mouse_3.getPressed()
                if buttons != prevButtonState:  # button state changed?
                    prevButtonState = buttons
                    if sum(buttons) > 0:  # state changed to a new click
                        # check if the mouse was inside our 'clickable' objects
                        gotValidClick = False
                        clickableList = environmenttools.getFromNames([left_box,right_box], namespace=locals())
                        for obj in clickableList:
                            # is this object clicked on?
                            if obj.contains(mouse_3):
                                gotValidClick = True
                                mouse_3.clicked_name.append(obj.name)
                        if not gotValidClick:
                            mouse_3.clicked_name.append(None)
                        x, y = mouse_3.getPos()
                        mouse_3.x.append(float(x))
                        mouse_3.y.append(float(y))
                        buttons = mouse_3.getPressed()
                        mouse_3.leftButton.append(buttons[0])
                        mouse_3.midButton.append(buttons[1])
                        mouse_3.rightButton.append(buttons[2])
                        mouse_3.time.append(mouse_3.mouseClock.getTime())
                        if gotValidClick:
                            continueRoutine = False  # end routine on response
            
            # *left_box* updates
            
            # if left_box is starting this frame...
            if left_box.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                left_box.frameNStart = frameN  # exact frame index
                left_box.tStart = t  # local t and not account for scr refresh
                left_box.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(left_box, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'left_box.started')
                # update status
                left_box.status = STARTED
                left_box.setAutoDraw(True)
            
            # if left_box is active this frame...
            if left_box.status == STARTED:
                # update params
                pass
            
            # *right_box* updates
            
            # if right_box is starting this frame...
            if right_box.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                right_box.frameNStart = frameN  # exact frame index
                right_box.tStart = t  # local t and not account for scr refresh
                right_box.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(right_box, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'right_box.started')
                # update status
                right_box.status = STARTED
                right_box.setAutoDraw(True)
            
            # if right_box is active this frame...
            if right_box.status == STARTED:
                # update params
                pass
            
            # *safe* updates
            
            # if safe is starting this frame...
            if safe.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                safe.frameNStart = frameN  # exact frame index
                safe.tStart = t  # local t and not account for scr refresh
                safe.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(safe, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'safe.started')
                # update status
                safe.status = STARTED
                safe.setAutoDraw(True)
            
            # if safe is active this frame...
            if safe.status == STARTED:
                # update params
                pass
            
            # *risky* updates
            
            # if risky is starting this frame...
            if risky.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                risky.frameNStart = frameN  # exact frame index
                risky.tStart = t  # local t and not account for scr refresh
                risky.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(risky, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'risky.started')
                # update status
                risky.status = STARTED
                risky.setAutoDraw(True)
            
            # if risky is active this frame...
            if risky.status == STARTED:
                # update params
                pass
            
            # check for quit (typically the Esc key)
            if defaultKeyboard.getKeys(keyList=["escape"]):
                thisExp.status = FINISHED
            if thisExp.status == FINISHED or endExpNow:
                endExperiment(thisExp, win=win)
                return
            # pause experiment here if requested
            if thisExp.status == PAUSED:
                pauseExperiment(
                    thisExp=thisExp, 
                    win=win, 
                    timers=[routineTimer, globalClock], 
                    currentRoutine=decision,
                )
                # skip the frame we paused on
                continue
            
            # has a Component requested the Routine to end?
            if not continueRoutine:
                decision.forceEnded = routineForceEnded = True
            # has the Routine been forcibly ended?
            if decision.forceEnded or routineForceEnded:
                break
            # has every Component finished?
            continueRoutine = False
            for thisComponent in decision.components:
                if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                    continueRoutine = True
                    break  # at least one component has not yet finished
            
            # refresh the screen
            if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                win.flip()
        
        # --- Ending Routine "decision" ---
        for thisComponent in decision.components:
            if hasattr(thisComponent, "setAutoDraw"):
                thisComponent.setAutoDraw(False)
        # store stop times for decision
        decision.tStop = globalClock.getTime(format='float')
        decision.tStopRefresh = tThisFlipGlobal
        thisExp.addData('decision.stopped', decision.tStop)
        # store data for trials (TrialHandler)
        trials.addData('mouse_3.x', mouse_3.x)
        trials.addData('mouse_3.y', mouse_3.y)
        trials.addData('mouse_3.leftButton', mouse_3.leftButton)
        trials.addData('mouse_3.midButton', mouse_3.midButton)
        trials.addData('mouse_3.rightButton', mouse_3.rightButton)
        trials.addData('mouse_3.time', mouse_3.time)
        trials.addData('mouse_3.clicked_name', mouse_3.clicked_name)
        # Run 'End Routine' code from code_3
        # -----------------------------
        # 2. Convert inputs safely
        # -----------------------------
        try:
            estimate_value = float(type_box.text)
        except:
            estimate_value = None
        
        try:
            true_val = float(true_value)
        except:
            true_val = None
        
        try:
            thresh = float(threshold)
        except:
            thresh = None
        
        # -----------------------------
        # 3. Accuracy check
        # -----------------------------
        abs_error = None
        correct_response = 0
        
        if estimate_value is not None:
            abs_error = abs(estimate_value - true_val)
        
            if abs_error <= thresh:
                correct_response = 1
        # Choice & Point Logic
        # Get chosen box
        choice_text = mouse_3.clicked_name[0]
        
        # Map box to label
        if choice_text == "left_box":
            choice_label = "safe"
        elif choice_text == "right_box":
            choice_label = "risky"
        
        # Compute earned points
        if choice_label == "safe":
            earned_points = 20
        else:  # risky
            if correct_response == 1:
                earned_points = 80
            else:
                earned_points = 0
        
        # Update total
        total_points += earned_points
        
        
        # -----------------------------
        # 7. Debug (before save)
        # -----------------------------
        print("DEBUG TRUE:", true_value, type(true_value))
        print("DEBUG THRESH:", threshold, type(threshold))
        print("DEBUG EST:", estimate_value, type(estimate_value))
        print("DEBUG ERR:", abs_error, type(abs_error))
        print("DEBUG POINT:", earned_points, type(earned_points))
        
        # -----------------------------
        # 8. Save data
        # -----------------------------
        thisExp.addData("choice_text", choice_text)
        thisExp.addData("choice_label", choice_label)
        thisExp.addData("estimate_value", estimate_value)
        thisExp.addData("estimate_error", abs_error )
        thisExp.addData("true_value", true_val)
        thisExp.addData("threshold", thresh)
        thisExp.addData("correct_response", correct_response)
        thisExp.addData("earned_points", earned_points)
        thisExp.addData("total_points", total_points)
        
        
        # the Routine "decision" was not non-slip safe, so reset the non-slip timer
        routineTimer.reset()
        # mark thisTrial as finished
        if hasattr(thisTrial, 'status'):
            thisTrial.status = FINISHED
        # if awaiting a pause, pause now
        if trials.status == PAUSED:
            thisExp.status = PAUSED
            pauseExperiment(
                thisExp=thisExp, 
                win=win, 
                timers=[globalClock], 
            )
            # once done pausing, restore running status
            trials.status = STARTED
        thisExp.nextEntry()
        
    # completed 1.0 repeats of 'trials'
    trials.status = FINISHED
    
    if thisSession is not None:
        # if running in a Session with a Liaison client, send data up to now
        thisSession.sendExperimentData()
    
    # --- Prepare to start Routine "feed" ---
    # create an object to store info about Routine feed
    feed = data.Routine(
        name='feed',
        components=[checkpoint],
    )
    feed.status = NOT_STARTED
    continueRoutine = True
    # update component parameters for each repeat
    # Run 'Begin Routine' code from final_code
    checkpoint.text = ("Thank you for participating\n\n"
     "Your final score was:" + str(total_points))
    
    # store start times for feed
    feed.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
    feed.tStart = globalClock.getTime(format='float')
    feed.status = STARTED
    thisExp.addData('feed.started', feed.tStart)
    feed.maxDuration = None
    # keep track of which components have finished
    feedComponents = feed.components
    for thisComponent in feed.components:
        thisComponent.tStart = None
        thisComponent.tStop = None
        thisComponent.tStartRefresh = None
        thisComponent.tStopRefresh = None
        if hasattr(thisComponent, 'status'):
            thisComponent.status = NOT_STARTED
    # reset timers
    t = 0
    _timeToFirstFrame = win.getFutureFlipTime(clock="now")
    frameN = -1
    
    # --- Run Routine "feed" ---
    thisExp.currentRoutine = feed
    feed.forceEnded = routineForceEnded = not continueRoutine
    while continueRoutine and routineTimer.getTime() < 5.0:
        # get current time
        t = routineTimer.getTime()
        tThisFlip = win.getFutureFlipTime(clock=routineTimer)
        tThisFlipGlobal = win.getFutureFlipTime(clock=None)
        frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
        # update/draw components on each frame
        
        # *checkpoint* updates
        
        # if checkpoint is starting this frame...
        if checkpoint.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            checkpoint.frameNStart = frameN  # exact frame index
            checkpoint.tStart = t  # local t and not account for scr refresh
            checkpoint.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(checkpoint, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'checkpoint.started')
            # update status
            checkpoint.status = STARTED
            checkpoint.setAutoDraw(True)
        
        # if checkpoint is active this frame...
        if checkpoint.status == STARTED:
            # update params
            pass
        
        # if checkpoint is stopping this frame...
        if checkpoint.status == STARTED:
            # is it time to stop? (based on global clock, using actual start)
            if tThisFlipGlobal > checkpoint.tStartRefresh + 5-frameTolerance:
                # keep track of stop time/frame for later
                checkpoint.tStop = t  # not accounting for scr refresh
                checkpoint.tStopRefresh = tThisFlipGlobal  # on global time
                checkpoint.frameNStop = frameN  # exact frame index
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'checkpoint.stopped')
                # update status
                checkpoint.status = FINISHED
                checkpoint.setAutoDraw(False)
        
        # check for quit (typically the Esc key)
        if defaultKeyboard.getKeys(keyList=["escape"]):
            thisExp.status = FINISHED
        if thisExp.status == FINISHED or endExpNow:
            endExperiment(thisExp, win=win)
            return
        # pause experiment here if requested
        if thisExp.status == PAUSED:
            pauseExperiment(
                thisExp=thisExp, 
                win=win, 
                timers=[routineTimer, globalClock], 
                currentRoutine=feed,
            )
            # skip the frame we paused on
            continue
        
        # has a Component requested the Routine to end?
        if not continueRoutine:
            feed.forceEnded = routineForceEnded = True
        # has the Routine been forcibly ended?
        if feed.forceEnded or routineForceEnded:
            break
        # has every Component finished?
        continueRoutine = False
        for thisComponent in feed.components:
            if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                continueRoutine = True
                break  # at least one component has not yet finished
        
        # refresh the screen
        if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
            win.flip()
    
    # --- Ending Routine "feed" ---
    for thisComponent in feed.components:
        if hasattr(thisComponent, "setAutoDraw"):
            thisComponent.setAutoDraw(False)
    # store stop times for feed
    feed.tStop = globalClock.getTime(format='float')
    feed.tStopRefresh = tThisFlipGlobal
    thisExp.addData('feed.stopped', feed.tStop)
    # using non-slip timing so subtract the expected duration of this Routine (unless ended on request)
    if feed.maxDurationReached:
        routineTimer.addTime(-feed.maxDuration)
    elif feed.forceEnded:
        routineTimer.reset()
    else:
        routineTimer.addTime(-5.000000)
    thisExp.nextEntry()
    
    # --- Prepare to start Routine "debrief" ---
    # create an object to store info about Routine debrief
    debrief = data.Routine(
        name='debrief',
        components=[text_2],
    )
    debrief.status = NOT_STARTED
    continueRoutine = True
    # update component parameters for each repeat
    # store start times for debrief
    debrief.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
    debrief.tStart = globalClock.getTime(format='float')
    debrief.status = STARTED
    thisExp.addData('debrief.started', debrief.tStart)
    debrief.maxDuration = None
    # keep track of which components have finished
    debriefComponents = debrief.components
    for thisComponent in debrief.components:
        thisComponent.tStart = None
        thisComponent.tStop = None
        thisComponent.tStartRefresh = None
        thisComponent.tStopRefresh = None
        if hasattr(thisComponent, 'status'):
            thisComponent.status = NOT_STARTED
    # reset timers
    t = 0
    _timeToFirstFrame = win.getFutureFlipTime(clock="now")
    frameN = -1
    
    # --- Run Routine "debrief" ---
    thisExp.currentRoutine = debrief
    debrief.forceEnded = routineForceEnded = not continueRoutine
    while continueRoutine and routineTimer.getTime() < 25.0:
        # get current time
        t = routineTimer.getTime()
        tThisFlip = win.getFutureFlipTime(clock=routineTimer)
        tThisFlipGlobal = win.getFutureFlipTime(clock=None)
        frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
        # update/draw components on each frame
        
        # *text_2* updates
        
        # if text_2 is starting this frame...
        if text_2.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            text_2.frameNStart = frameN  # exact frame index
            text_2.tStart = t  # local t and not account for scr refresh
            text_2.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(text_2, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'text_2.started')
            # update status
            text_2.status = STARTED
            text_2.setAutoDraw(True)
        
        # if text_2 is active this frame...
        if text_2.status == STARTED:
            # update params
            pass
        
        # if text_2 is stopping this frame...
        if text_2.status == STARTED:
            # is it time to stop? (based on global clock, using actual start)
            if tThisFlipGlobal > text_2.tStartRefresh + 25-frameTolerance:
                # keep track of stop time/frame for later
                text_2.tStop = t  # not accounting for scr refresh
                text_2.tStopRefresh = tThisFlipGlobal  # on global time
                text_2.frameNStop = frameN  # exact frame index
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'text_2.stopped')
                # update status
                text_2.status = FINISHED
                text_2.setAutoDraw(False)
        
        # check for quit (typically the Esc key)
        if defaultKeyboard.getKeys(keyList=["escape"]):
            thisExp.status = FINISHED
        if thisExp.status == FINISHED or endExpNow:
            endExperiment(thisExp, win=win)
            return
        # pause experiment here if requested
        if thisExp.status == PAUSED:
            pauseExperiment(
                thisExp=thisExp, 
                win=win, 
                timers=[routineTimer, globalClock], 
                currentRoutine=debrief,
            )
            # skip the frame we paused on
            continue
        
        # has a Component requested the Routine to end?
        if not continueRoutine:
            debrief.forceEnded = routineForceEnded = True
        # has the Routine been forcibly ended?
        if debrief.forceEnded or routineForceEnded:
            break
        # has every Component finished?
        continueRoutine = False
        for thisComponent in debrief.components:
            if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                continueRoutine = True
                break  # at least one component has not yet finished
        
        # refresh the screen
        if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
            win.flip()
    
    # --- Ending Routine "debrief" ---
    for thisComponent in debrief.components:
        if hasattr(thisComponent, "setAutoDraw"):
            thisComponent.setAutoDraw(False)
    # store stop times for debrief
    debrief.tStop = globalClock.getTime(format='float')
    debrief.tStopRefresh = tThisFlipGlobal
    thisExp.addData('debrief.stopped', debrief.tStop)
    # using non-slip timing so subtract the expected duration of this Routine (unless ended on request)
    if debrief.maxDurationReached:
        routineTimer.addTime(-debrief.maxDuration)
    elif debrief.forceEnded:
        routineTimer.reset()
    else:
        routineTimer.addTime(-25.000000)
    thisExp.nextEntry()
    
    # mark experiment as finished
    endExperiment(thisExp, win=win)


def saveData(thisExp):
    """
    Save data from this experiment
    
    Parameters
    ==========
    thisExp : psychopy.data.ExperimentHandler
        Handler object for this experiment, contains the data to save and information about 
        where to save it to.
    """
    filename = thisExp.dataFileName
    # these shouldn't be strictly necessary (should auto-save)
    thisExp.saveAsWideText(filename + '.csv', delim='auto')
    thisExp.saveAsPickle(filename)


def endExperiment(thisExp, win=None):
    """
    End this experiment, performing final shut down operations.
    
    This function does NOT close the window or end the Python process - use `quit` for this.
    
    Parameters
    ==========
    thisExp : psychopy.data.ExperimentHandler
        Handler object for this experiment, contains the data to save and information about 
        where to save it to.
    win : psychopy.visual.Window
        Window for this experiment.
    """
    if win is not None:
        # remove autodraw from all current components
        win.clearAutoDraw()
        # Flip one final time so any remaining win.callOnFlip() 
        # and win.timeOnFlip() tasks get executed
        win.flip()
    # return console logger level to WARNING
    logging.console.setLevel(logging.WARNING)
    # mark experiment handler as finished
    thisExp.status = FINISHED
    # run any 'at exit' functions
    for fcn in runAtExit:
        fcn()
    logging.flush()


def quit(thisExp, win=None, thisSession=None):
    """
    Fully quit, closing the window and ending the Python process.
    
    Parameters
    ==========
    win : psychopy.visual.Window
        Window to close.
    thisSession : psychopy.session.Session or None
        Handle of the Session object this experiment is being run from, if any.
    """
    thisExp.abort()  # or data files will save again on exit
    # make sure everything is closed down
    if win is not None:
        # Flip one final time so any remaining win.callOnFlip() 
        # and win.timeOnFlip() tasks get executed before quitting
        win.flip()
        win.close()
    logging.flush()
    if thisSession is not None:
        thisSession.stop()
    # terminate Python process
    core.quit()


# if running this experiment as a script...
if __name__ == '__main__':
    # call all functions in order
    expInfo = showExpInfoDlg(expInfo=expInfo)
    thisExp = setupData(expInfo=expInfo)
    logFile = setupLogging(filename=thisExp.dataFileName)
    win = setupWindow(expInfo=expInfo)
    setupDevices(expInfo=expInfo, thisExp=thisExp, win=win)
    run(
        expInfo=expInfo, 
        thisExp=thisExp, 
        win=win,
        globalClock='float'
    )
    saveData(thisExp=thisExp)
    quit(thisExp=thisExp, win=win)
