/******************** 
 * Pilot_Audio *
 ********************/

import { core, data, sound, util, visual, hardware } from './lib/psychojs-2025.2.4.js';
const { PsychoJS } = core;
const { TrialHandler, MultiStairHandler } = data;
const { Scheduler } = util;
//some handy aliases as in the psychopy scripts;
const { abs, sin, cos, PI: pi, sqrt } = Math;
const { round } = util;


// store info about the experiment session:
let expName = 'Pilot_Audio';  // from the Builder filename that created this script
let expInfo = {
    'participant': `${util.pad(Number.parseFloat(util.randint(0, 999999)).toFixed(0), 6)}`,
    'session': '001',
};
let PILOTING = util.getUrlParameters().has('__pilotToken');

// Start code blocks for 'Before Experiment'
// init psychoJS:
const psychoJS = new PsychoJS({
  debug: true
});

// open window:
psychoJS.openWindow({
  fullscr: true,
  color: new util.Color([0,0,0]),
  units: 'height',
  waitBlanking: true,
  backgroundImage: '',
  backgroundFit: 'none',
});
// schedule the experiment:
psychoJS.schedule(psychoJS.gui.DlgFromDict({
  dictionary: expInfo,
  title: expName
}));

const flowScheduler = new Scheduler(psychoJS);
const dialogCancelScheduler = new Scheduler(psychoJS);
psychoJS.scheduleCondition(function() { return (psychoJS.gui.dialogComponent.button === 'OK'); },flowScheduler, dialogCancelScheduler);

// flowScheduler gets run if the participants presses OK
flowScheduler.add(updateInfo); // add timeStamp
flowScheduler.add(experimentInit);
flowScheduler.add(introRoutineBegin());
flowScheduler.add(introRoutineEachFrame());
flowScheduler.add(introRoutineEnd());
const trialsLoopScheduler = new Scheduler(psychoJS);
flowScheduler.add(trialsLoopBegin(trialsLoopScheduler));
flowScheduler.add(trialsLoopScheduler);
flowScheduler.add(trialsLoopEnd);





flowScheduler.add(feedRoutineBegin());
flowScheduler.add(feedRoutineEachFrame());
flowScheduler.add(feedRoutineEnd());
flowScheduler.add(debriefRoutineBegin());
flowScheduler.add(debriefRoutineEachFrame());
flowScheduler.add(debriefRoutineEnd());
flowScheduler.add(quitPsychoJS, 'Thank you for your patience.', true);

// quit if user presses Cancel in dialog box:
dialogCancelScheduler.add(quitPsychoJS, 'Thank you for your patience.', false);

psychoJS.start({
  expName: expName,
  expInfo: expInfo,
  resources: [
    // resources:
    {'name': 'audio_condition.xlsx', 'path': 'audio_condition.xlsx'},
    {'name': 'audstimuli/A5.wav', 'path': 'audstimuli/A5.wav'},
    {'name': 'audstimuli/A9.wav', 'path': 'audstimuli/A9.wav'},
    {'name': 'audstimuli/A6.wav', 'path': 'audstimuli/A6.wav'},
    {'name': 'audstimuli/A10.wav', 'path': 'audstimuli/A10.wav'},
  ]
});

psychoJS.experimentLogger.setLevel(core.Logger.ServerLevel.INFO);


var currentLoop;
var frameDur;
async function updateInfo() {
  currentLoop = psychoJS.experiment;  // right now there are no loops
  expInfo['date'] = util.MonotonicClock.getDateStr();  // add a simple timestamp
  expInfo['expName'] = expName;
  expInfo['psychopyVersion'] = '2025.2.4';
  expInfo['OS'] = window.navigator.platform;


  // store frame rate of monitor if we can measure it successfully
  expInfo['frameRate'] = psychoJS.window.getActualFrameRate();
  if (typeof expInfo['frameRate'] !== 'undefined')
    frameDur = 1.0 / Math.round(expInfo['frameRate']);
  else
    frameDur = 1.0 / 60.0; // couldn't get a reliable measure so guess

  // add info from the URL:
  util.addInfoFromUrl(expInfo);
  

  
  psychoJS.experiment.dataFileName = (("." + "/") + `data/${expInfo["participant"]}_${expName}_${expInfo["date"]}`);
  psychoJS.experiment.field_separator = '\t';


  return Scheduler.Event.NEXT;
}


var introClock;
var intro_text;
var key_resp;
var stimuliClock;
var audio;
var estimateClock;
var num_text;
var type_box;
var mouse_1;
var estimate_value;
var next_btn;
var text_3;
var confidenceClock;
var rating;
var slider;
var mouse_2;
var confi_btn;
var confi_text;
var decisionClock;
var text_choice;
var mouse_3;
var total_points;
var true_val;
var thresh;
var earned_points;
var correct_response;
var choice_text;
var abs_error;
var left_box;
var right_box;
var safe;
var risky;
var feedClock;
var checkpoint;
var debriefClock;
var text_2;
var globalClock;
var routineTimer;
async function experimentInit() {
  // Initialize components for Routine "intro"
  introClock = new util.Clock();
  intro_text = new visual.TextStim({
    win: psychoJS.window,
    name: 'intro_text',
    text: '\nWelcome to the task!\n\nYou will  hear beeps.\nEstimate how many there were.\nThen rate your confidence and make a decision.\n\nPress SPACE to continue.\n\n',
    font: 'Arial',
    units: undefined, 
    pos: [0, 0], draggable: false, height: 0.05,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: 0.0 
  });
  
  key_resp = new core.Keyboard({psychoJS: psychoJS, clock: new util.Clock(), waitForStart: true});
  
  // Initialize components for Routine "stimuli"
  stimuliClock = new util.Clock();
  audio = new sound.Sound({
      win: psychoJS.window,
      value: 'A',
      secs: (- 1),
      });
  audio.setVolume(1.0);
  audio.isPlaying = false;
  audio.isFinished = false;
  // Initialize components for Routine "estimate"
  estimateClock = new util.Clock();
  num_text = new visual.TextStim({
    win: psychoJS.window,
    name: 'num_text',
    text: ' Enter how many beeps you heard\n',
    font: 'Arial',
    units: undefined, 
    pos: [0, 0.2], draggable: false, height: 0.05,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color((1.0000, 1.0000, 1.0000)),  opacity: undefined,
    depth: 0.0 
  });
  
  type_box = new visual.TextBox({
    win: psychoJS.window,
    name: 'type_box',
    text: '',
    placeholder: 'Type here...',
    font: 'Arial',
    pos: [0, 0], 
    draggable: false,
    letterHeight: 0.05,
    lineSpacing: 1.0,
    size: [0.5, 0.2],  units: undefined, 
    ori: 0.0,
    color: [(- 1), (- 1), (- 1)], colorSpace: 'rgb',
    fillColor: [0.5, 0.5, 0.5], borderColor: [(- 1), (- 1), (- 1)],
    languageStyle: 'LTR',
    bold: false, italic: false,
    opacity: undefined,
    padding: 0.0,
    alignment: 'center',
    overflow: 'visible',
    editable: true,
    multiline: true,
    anchor: 'center',
    depth: -1.0 
  });
  
  mouse_1 = new core.Mouse({
    win: psychoJS.window,
  });
  mouse_1.mouseClock = new util.Clock();
  // Run 'Begin Experiment' code from code_1
  estimate_value = null;
  mouse_1.clickReset();
  type_box.text = "";
  
  next_btn = new visual.Rect ({
    win: psychoJS.window, name: 'next_btn', 
    width: [0.5, 0.1][0], height: [0.5, 0.1][1],
    ori: 0.0, 
    pos: [0, (- 0.3)], 
    draggable: false, 
    anchor: 'center', 
    lineWidth: 1.0, 
    lineColor: new util.Color([(- 1), (- 1), (- 1)]), 
    fillColor: new util.Color([1, (- 1), (- 1)]), 
    colorSpace: 'rgb', 
    opacity: undefined, 
    depth: -4, 
    interpolate: true, 
  });
  
  text_3 = new visual.TextStim({
    win: psychoJS.window,
    name: 'text_3',
    text: 'Continue',
    font: 'Arial',
    units: undefined, 
    pos: [0, (- 0.3)], draggable: false, height: 0.05,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -5.0 
  });
  
  // Initialize components for Routine "confidence"
  confidenceClock = new util.Clock();
  rating = new visual.TextStim({
    win: psychoJS.window,
    name: 'rating',
    text: 'How confident are you in your previous answer?\n\nChoose a rating and click continue\n',
    font: 'Arial',
    units: undefined, 
    pos: [0, 0.2], draggable: false, height: 0.05,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: 0.0 
  });
  
  slider = new visual.Slider({
    win: psychoJS.window, name: 'slider',
    startValue: undefined,
    size: [1.2, 0.1], pos: [0, 0], ori: 0.0, units: psychoJS.window.units,
    labels: ["Not confident ", "Slightly", "Moderate", "Confident", "Very confident"], fontSize: 0.05, ticks: [1, 2, 3, 4, 5],
    granularity: 1.0, style: ["RATING"],
    color: new util.Color((1.0000, 1.0000, 1.0000)), markerColor: new util.Color('Red'), lineColor: new util.Color('White'), 
    opacity: undefined, fontFamily: 'Noto Sans', bold: true, italic: false, depth: -1, 
    flip: false,
  });
  
  mouse_2 = new core.Mouse({
    win: psychoJS.window,
  });
  mouse_2.mouseClock = new util.Clock();
  // Run 'Begin Experiment' code from code_2
  mouse_2.clickReset();
  
  confi_btn = new visual.Rect ({
    win: psychoJS.window, name: 'confi_btn', 
    width: [0.5, 0.1][0], height: [0.5, 0.1][1],
    ori: 0.0, 
    pos: [0, (- 0.3)], 
    draggable: false, 
    anchor: 'center', 
    lineWidth: 1.0, 
    lineColor: new util.Color('white'), 
    fillColor: new util.Color([1, (- 1), (- 1)]), 
    colorSpace: 'rgb', 
    opacity: undefined, 
    depth: -4, 
    interpolate: true, 
  });
  
  confi_text = new visual.TextStim({
    win: psychoJS.window,
    name: 'confi_text',
    text: 'Continue',
    font: 'Arial',
    units: undefined, 
    pos: [0, (- 0.3)], draggable: false, height: 0.05,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color([1, 1, 1]),  opacity: undefined,
    depth: -5.0 
  });
  
  // Initialize components for Routine "decision"
  decisionClock = new util.Clock();
  text_choice = new visual.TextStim({
    win: psychoJS.window,
    name: 'text_choice',
    text: 'Make a final decision by clicking one choice',
    font: 'Arial',
    units: undefined, 
    pos: [0, 0.2], draggable: false, height: 0.05,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color([(- 1), (- 1), (- 1)]),  opacity: undefined,
    depth: 0.0 
  });
  
  mouse_3 = new core.Mouse({
    win: psychoJS.window,
  });
  mouse_3.mouseClock = new util.Clock();
  // Run 'Begin Experiment' code from code_3
  total_points = 0;
  estimate_value = null;
  true_val = null;
  thresh = null;
  earned_points = 0;
  correct_response = 0;
  choice_text = null;
  abs_error = null;
  
  left_box = new visual.Rect ({
    win: psychoJS.window, name: 'left_box', 
    width: [0.2, 0.2][0], height: [0.2, 0.2][1],
    ori: 0.0, 
    pos: [(- 0.4), (- 0.2)], 
    draggable: false, 
    anchor: 'center', 
    lineWidth: 1.0, 
    lineColor: new util.Color('white'), 
    fillColor: new util.Color([0.5, 0.5, 0.5]), 
    colorSpace: 'rgb', 
    opacity: undefined, 
    depth: -3, 
    interpolate: true, 
  });
  
  right_box = new visual.Rect ({
    win: psychoJS.window, name: 'right_box', 
    width: [0.2, 0.2][0], height: [0.2, 0.2][1],
    ori: 0.0, 
    pos: [0.4, (- 0.2)], 
    draggable: false, 
    anchor: 'center', 
    lineWidth: 1.0, 
    lineColor: new util.Color('white'), 
    fillColor: new util.Color([0.5, 0.5, 0.5]), 
    colorSpace: 'rgb', 
    opacity: undefined, 
    depth: -4, 
    interpolate: true, 
  });
  
  safe = new visual.TextStim({
    win: psychoJS.window,
    name: 'safe',
    text: 'Safe (20 points)',
    font: 'Arial',
    units: undefined, 
    pos: [(- 0.4), 0], draggable: false, height: 0.05,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -5.0 
  });
  
  risky = new visual.TextStim({
    win: psychoJS.window,
    name: 'risky',
    text: 'Risky (80 or 0 points)',
    font: 'Arial',
    units: undefined, 
    pos: [0.4, 0], draggable: false, height: 0.05,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color([1, 1, 1]),  opacity: undefined,
    depth: -6.0 
  });
  
  // Initialize components for Routine "feed"
  feedClock = new util.Clock();
  checkpoint = new visual.TextStim({
    win: psychoJS.window,
    name: 'checkpoint',
    text: '',
    font: 'Arial',
    units: undefined, 
    pos: [0, 0], draggable: false, height: 0.05,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color([1, 1, 1]),  opacity: undefined,
    depth: 0.0 
  });
  
  // Initialize components for Routine "debrief"
  debriefClock = new util.Clock();
  text_2 = new visual.TextStim({
    win: psychoJS.window,
    name: 'text_2',
    text: 'Thank you very much for taking part in this study!.\n\nThis is the end of the experiment\n\nWhat was the study about?\n\nNow that the study is over, we can tell you more about it. The aim of the study was to understand how people make decisions when estimating numbers under uncertainty, even when the information is presented through different senses (sight or hearing). During the experiment, you were shown sequences of dots or beeps and were asked to estimate the number of items presented with, rate your confidence and make choices between different choices for gaining points. Your responses help us learn more about how people make decisions in the face of uncertainty concerning the outcome of previous decisions.\n\nIf you have any questions about the research and wish to discuss them with the researchers, please use the following contact email: \n\nStudent Researcher: w19732972@westminster.ac.uk\nProject Supervisor: d.williams04@westminster.ac.uk\n\nThis session will end in a few seconds',
    font: 'Arial',
    units: undefined, 
    pos: [0, 0], draggable: false, height: 0.032,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color([1, 1, 1]),  opacity: undefined,
    depth: 0.0 
  });
  
  // Create some handy timers
  globalClock = new util.Clock();  // to track the time since experiment started
  routineTimer = new util.CountdownTimer();  // to track time remaining of each (non-slip) routine
  
  return Scheduler.Event.NEXT;
}


var t;
var frameN;
var continueRoutine;
var routineForceEnded;
var introMaxDurationReached;
var _key_resp_allKeys;
var introMaxDuration;
var introComponents;
function introRoutineBegin(snapshot) {
  return async function () {
    TrialHandler.fromSnapshot(snapshot); // ensure that .thisN vals are up to date
    
    //--- Prepare to start Routine 'intro' ---
    t = 0;
    frameN = -1;
    continueRoutine = true; // until we're told otherwise
    // keep track of whether this Routine was forcibly ended
    routineForceEnded = false;
    introClock.reset();
    routineTimer.reset();
    introMaxDurationReached = false;
    // update component parameters for each repeat
    key_resp.keys = undefined;
    key_resp.rt = undefined;
    _key_resp_allKeys = [];
    psychoJS.experiment.addData('intro.started', globalClock.getTime());
    introMaxDuration = null
    // keep track of which components have finished
    introComponents = [];
    introComponents.push(intro_text);
    introComponents.push(key_resp);
    
    for (const thisComponent of introComponents)
      if ('status' in thisComponent)
        thisComponent.status = PsychoJS.Status.NOT_STARTED;
    return Scheduler.Event.NEXT;
  }
}


function introRoutineEachFrame() {
  return async function () {
    //--- Loop for each frame of Routine 'intro' ---
    // get current time
    t = introClock.getTime();
    frameN = frameN + 1;// number of completed frames (so 0 is the first frame)
    // update/draw components on each frame
    
    // *intro_text* updates
    if (t >= 0.0 && intro_text.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      intro_text.tStart = t;  // (not accounting for frame time here)
      intro_text.frameNStart = frameN;  // exact frame index
      
      intro_text.setAutoDraw(true);
    }
    
    
    // if intro_text is active this frame...
    if (intro_text.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *key_resp* updates
    if (t >= 0.0 && key_resp.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      key_resp.tStart = t;  // (not accounting for frame time here)
      key_resp.frameNStart = frameN;  // exact frame index
      
      // keyboard checking is just starting
      psychoJS.window.callOnFlip(function() { key_resp.clock.reset(); });  // t=0 on next screen flip
      psychoJS.window.callOnFlip(function() { key_resp.start(); }); // start on screen flip
      psychoJS.window.callOnFlip(function() { key_resp.clearEvents(); });
    }
    
    // if key_resp is active this frame...
    if (key_resp.status === PsychoJS.Status.STARTED) {
      let theseKeys = key_resp.getKeys({
        keyList: typeof ['y','n','left','right','space'] === 'string' ? [['y','n','left','right','space']] : ['y','n','left','right','space'], 
        waitRelease: false
      });
      _key_resp_allKeys = _key_resp_allKeys.concat(theseKeys);
      if (_key_resp_allKeys.length > 0) {
        key_resp.keys = _key_resp_allKeys[_key_resp_allKeys.length - 1].name;  // just the last key pressed
        key_resp.rt = _key_resp_allKeys[_key_resp_allKeys.length - 1].rt;
        key_resp.duration = _key_resp_allKeys[_key_resp_allKeys.length - 1].duration;
        // a response ends the routine
        continueRoutine = false;
      }
    }
    
    // check for quit (typically the Esc key)
    if (psychoJS.experiment.experimentEnded || psychoJS.eventManager.getKeys({keyList:['escape']}).length > 0) {
      return quitPsychoJS('The [Escape] key was pressed. Goodbye!', false);
    }
    
    // check if the Routine should terminate
    if (!continueRoutine) {  // a component has requested a forced-end of Routine
      routineForceEnded = true;
      return Scheduler.Event.NEXT;
    }
    
    continueRoutine = false;  // reverts to True if at least one component still running
    for (const thisComponent of introComponents)
      if ('status' in thisComponent && thisComponent.status !== PsychoJS.Status.FINISHED) {
        continueRoutine = true;
        break;
      }
    
    // refresh the screen if continuing
    if (continueRoutine) {
      return Scheduler.Event.FLIP_REPEAT;
    } else {
      return Scheduler.Event.NEXT;
    }
  };
}


function introRoutineEnd(snapshot) {
  return async function () {
    //--- Ending Routine 'intro' ---
    for (const thisComponent of introComponents) {
      if (typeof thisComponent.setAutoDraw === 'function') {
        thisComponent.setAutoDraw(false);
      }
    }
    psychoJS.experiment.addData('intro.stopped', globalClock.getTime());
    key_resp.stop();
    // the Routine "intro" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset();
    
    // Routines running outside a loop should always advance the datafile row
    if (currentLoop === psychoJS.experiment) {
      psychoJS.experiment.nextEntry(snapshot);
    }
    return Scheduler.Event.NEXT;
  }
}


var trials;
function trialsLoopBegin(trialsLoopScheduler, snapshot) {
  return async function() {
    TrialHandler.fromSnapshot(snapshot); // update internal variables (.thisN etc) of the loop
    
    // set up handler to look after randomisation of conditions etc
    trials = new TrialHandler({
      psychoJS: psychoJS,
      nReps: 1, method: TrialHandler.Method.SEQUENTIAL,
      extraInfo: expInfo, originPath: undefined,
      trialList: 'audio_condition.xlsx',
      seed: 12345, name: 'trials'
    });
    psychoJS.experiment.addLoop(trials); // add the loop to the experiment
    currentLoop = trials;  // we're now the current loop
    
    // Schedule all the trials in the trialList:
    for (const thisTrial of trials) {
      snapshot = trials.getSnapshot();
      trialsLoopScheduler.add(importConditions(snapshot));
      trialsLoopScheduler.add(stimuliRoutineBegin(snapshot));
      trialsLoopScheduler.add(stimuliRoutineEachFrame());
      trialsLoopScheduler.add(stimuliRoutineEnd(snapshot));
      trialsLoopScheduler.add(estimateRoutineBegin(snapshot));
      trialsLoopScheduler.add(estimateRoutineEachFrame());
      trialsLoopScheduler.add(estimateRoutineEnd(snapshot));
      trialsLoopScheduler.add(confidenceRoutineBegin(snapshot));
      trialsLoopScheduler.add(confidenceRoutineEachFrame());
      trialsLoopScheduler.add(confidenceRoutineEnd(snapshot));
      trialsLoopScheduler.add(decisionRoutineBegin(snapshot));
      trialsLoopScheduler.add(decisionRoutineEachFrame());
      trialsLoopScheduler.add(decisionRoutineEnd(snapshot));
      trialsLoopScheduler.add(trialsLoopEndIteration(trialsLoopScheduler, snapshot));
    }
    
    return Scheduler.Event.NEXT;
  }
}


async function trialsLoopEnd() {
  // terminate loop
  psychoJS.experiment.removeLoop(trials);
  // update the current loop from the ExperimentHandler
  if (psychoJS.experiment._unfinishedLoops.length>0)
    currentLoop = psychoJS.experiment._unfinishedLoops.at(-1);
  else
    currentLoop = psychoJS.experiment;  // so we use addData from the experiment
  return Scheduler.Event.NEXT;
}


function trialsLoopEndIteration(scheduler, snapshot) {
  // ------Prepare for next entry------
  return async function () {
    if (typeof snapshot !== 'undefined') {
      // ------Check if user ended loop early------
      if (snapshot.finished) {
        // Check for and save orphaned data
        if (psychoJS.experiment.isEntryEmpty()) {
          psychoJS.experiment.nextEntry(snapshot);
        }
        scheduler.stop();
      } else {
        psychoJS.experiment.nextEntry(snapshot);
      }
    return Scheduler.Event.NEXT;
    }
  };
}


var stimuliMaxDurationReached;
var stimuliMaxDuration;
var stimuliComponents;
function stimuliRoutineBegin(snapshot) {
  return async function () {
    TrialHandler.fromSnapshot(snapshot); // ensure that .thisN vals are up to date
    
    //--- Prepare to start Routine 'stimuli' ---
    t = 0;
    frameN = -1;
    continueRoutine = true; // until we're told otherwise
    // keep track of whether this Routine was forcibly ended
    routineForceEnded = false;
    stimuliClock.reset();
    routineTimer.reset();
    stimuliMaxDurationReached = false;
    // update component parameters for each repeat
    audio.isFinished = false;
    audio.setValue(sound_file);
    audio.setVolume(1.0);
    psychoJS.experiment.addData('stimuli.started', globalClock.getTime());
    stimuliMaxDuration = null
    // keep track of which components have finished
    stimuliComponents = [];
    stimuliComponents.push(audio);
    
    for (const thisComponent of stimuliComponents)
      if ('status' in thisComponent)
        thisComponent.status = PsychoJS.Status.NOT_STARTED;
    return Scheduler.Event.NEXT;
  }
}


function stimuliRoutineEachFrame() {
  return async function () {
    //--- Loop for each frame of Routine 'stimuli' ---
    // get current time
    t = stimuliClock.getTime();
    frameN = frameN + 1;// number of completed frames (so 0 is the first frame)
    // update/draw components on each frame
    if (audio.status === STARTED) {
        audio.isPlaying = true;
        if (t >= (audio.getDuration() + audio.tStart)) {
            audio.isFinished = true;
        }
    }
    // start/stop audio
    if (t >= 0.1 && audio.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      audio.tStart = t;  // (not accounting for frame time here)
      audio.frameNStart = frameN;  // exact frame index
      
      psychoJS.window.callOnFlip(function(){ audio.play(); });  // screen flip
      audio.status = PsychoJS.Status.STARTED;
    }
    if (audio.status === PsychoJS.Status.STARTED && Boolean(false) || audio.isFinished) {
      // keep track of stop time/frame for later
      audio.tStop = t;  // not accounting for scr refresh
      audio.frameNStop = frameN;  // exact frame index
      // update status
      audio.status = PsychoJS.Status.FINISHED;
      // stop playback
      audio.stop();
      // audio has finished playback, so force end Routine
      continueRoutine = false;
    }
    // check for quit (typically the Esc key)
    if (psychoJS.experiment.experimentEnded || psychoJS.eventManager.getKeys({keyList:['escape']}).length > 0) {
      return quitPsychoJS('The [Escape] key was pressed. Goodbye!', false);
    }
    
    // check if the Routine should terminate
    if (!continueRoutine) {  // a component has requested a forced-end of Routine
      routineForceEnded = true;
      return Scheduler.Event.NEXT;
    }
    
    continueRoutine = false;  // reverts to True if at least one component still running
    for (const thisComponent of stimuliComponents)
      if ('status' in thisComponent && thisComponent.status !== PsychoJS.Status.FINISHED) {
        continueRoutine = true;
        break;
      }
    
    // refresh the screen if continuing
    if (continueRoutine) {
      return Scheduler.Event.FLIP_REPEAT;
    } else {
      return Scheduler.Event.NEXT;
    }
  };
}


function stimuliRoutineEnd(snapshot) {
  return async function () {
    //--- Ending Routine 'stimuli' ---
    for (const thisComponent of stimuliComponents) {
      if (typeof thisComponent.setAutoDraw === 'function') {
        thisComponent.setAutoDraw(false);
      }
    }
    psychoJS.experiment.addData('stimuli.stopped', globalClock.getTime());
    // the Routine "stimuli" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset();
    
    // Routines running outside a loop should always advance the datafile row
    if (currentLoop === psychoJS.experiment) {
      psychoJS.experiment.nextEntry(snapshot);
    }
    return Scheduler.Event.NEXT;
  }
}


var estimateMaxDurationReached;
var gotValidClick;
var estimateMaxDuration;
var estimateComponents;
function estimateRoutineBegin(snapshot) {
  return async function () {
    TrialHandler.fromSnapshot(snapshot); // ensure that .thisN vals are up to date
    
    //--- Prepare to start Routine 'estimate' ---
    t = 0;
    frameN = -1;
    continueRoutine = true; // until we're told otherwise
    // keep track of whether this Routine was forcibly ended
    routineForceEnded = false;
    estimateClock.reset();
    routineTimer.reset();
    estimateMaxDurationReached = false;
    // update component parameters for each repeat
    type_box.setText('');
    type_box.refresh();
    // setup some python lists for storing info about the mouse_1
    // current position of the mouse:
    mouse_1.x = [];
    mouse_1.y = [];
    mouse_1.leftButton = [];
    mouse_1.midButton = [];
    mouse_1.rightButton = [];
    mouse_1.time = [];
    mouse_1.clicked_name = [];
    gotValidClick = false; // until a click is received
    psychoJS.experiment.addData('estimate.started', globalClock.getTime());
    estimateMaxDuration = null
    // keep track of which components have finished
    estimateComponents = [];
    estimateComponents.push(num_text);
    estimateComponents.push(type_box);
    estimateComponents.push(mouse_1);
    estimateComponents.push(next_btn);
    estimateComponents.push(text_3);
    
    for (const thisComponent of estimateComponents)
      if ('status' in thisComponent)
        thisComponent.status = PsychoJS.Status.NOT_STARTED;
    return Scheduler.Event.NEXT;
  }
}


var prevButtonState;
var _mouseButtons;
var _mouseXYs;
var _pj;
function estimateRoutineEachFrame() {
  return async function () {
    //--- Loop for each frame of Routine 'estimate' ---
    // get current time
    t = estimateClock.getTime();
    frameN = frameN + 1;// number of completed frames (so 0 is the first frame)
    // update/draw components on each frame
    
    // *num_text* updates
    if (t >= 0.0 && num_text.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      num_text.tStart = t;  // (not accounting for frame time here)
      num_text.frameNStart = frameN;  // exact frame index
      
      num_text.setAutoDraw(true);
    }
    
    
    // if num_text is active this frame...
    if (num_text.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *type_box* updates
    if (t >= 0.0 && type_box.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      type_box.tStart = t;  // (not accounting for frame time here)
      type_box.frameNStart = frameN;  // exact frame index
      
      type_box.setAutoDraw(true);
    }
    
    
    // if type_box is active this frame...
    if (type_box.status === PsychoJS.Status.STARTED) {
    }
    
    // *mouse_1* updates
    if (t >= 0.0 && mouse_1.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      mouse_1.tStart = t;  // (not accounting for frame time here)
      mouse_1.frameNStart = frameN;  // exact frame index
      
      mouse_1.status = PsychoJS.Status.STARTED;
      mouse_1.mouseClock.reset();
      prevButtonState = mouse_1.getPressed();  // if button is down already this ISN'T a new click
    }
    
    // if mouse_1 is active this frame...
    if (mouse_1.status === PsychoJS.Status.STARTED) {
      _mouseButtons = mouse_1.getPressed();
      if (!_mouseButtons.every( (e,i,) => (e == prevButtonState[i]) )) { // button state changed?
        prevButtonState = _mouseButtons;
        if (_mouseButtons.reduce( (e, acc) => (e+acc) ) > 0) { // state changed to a new click
          // check if the mouse was inside our 'clickable' objects
          gotValidClick = false;
          mouse_1.clickableObjects = eval(next_btn)
          ;// make sure the mouse's clickable objects are an array
          if (!Array.isArray(mouse_1.clickableObjects)) {
              mouse_1.clickableObjects = [mouse_1.clickableObjects];
          }
          // iterate through clickable objects and check each
          for (const obj of mouse_1.clickableObjects) {
              if (obj.contains(mouse_1)) {
                  gotValidClick = true;
                  mouse_1.clicked_name.push(obj.name);
              }
          }
          if (!gotValidClick) {
              mouse_1.clicked_name.push(null);
          }
          _mouseXYs = mouse_1.getPos();
          mouse_1.x.push(_mouseXYs[0]);
          mouse_1.y.push(_mouseXYs[1]);
          mouse_1.leftButton.push(_mouseButtons[0]);
          mouse_1.midButton.push(_mouseButtons[1]);
          mouse_1.rightButton.push(_mouseButtons[2]);
          mouse_1.time.push(mouse_1.mouseClock.getTime());
          if (gotValidClick === true) { // end routine on response
            continueRoutine = false;
          }
        }
      }
    }
    // Run 'Each Frame' code from code_1
    var _pj;
    function _pj_snippets(container) {
        function in_es6(left, right) {
            if (((right instanceof Array) || ((typeof right) === "string"))) {
                return (right.indexOf(left) > (- 1));
            } else {
                if (((right instanceof Map) || (right instanceof Set) || (right instanceof WeakMap) || (right instanceof WeakSet))) {
                    return right.has(left);
                } else {
                    return (left in right);
                }
            }
        }
        container["in_es6"] = in_es6;
        return container;
    }
    _pj = {};
    _pj_snippets(_pj);
    if (mouse_1.clicked_name) {
        if (_pj.in_es6("next_btn", mouse_1.clicked_name)) {
            if ((type_box.text !== "")) {
                continueRoutine = false;
            }
        }
    }
    
    
    // *next_btn* updates
    if (t >= 0.0 && next_btn.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      next_btn.tStart = t;  // (not accounting for frame time here)
      next_btn.frameNStart = frameN;  // exact frame index
      
      next_btn.setAutoDraw(true);
    }
    
    
    // if next_btn is active this frame...
    if (next_btn.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *text_3* updates
    if (t >= 0.0 && text_3.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      text_3.tStart = t;  // (not accounting for frame time here)
      text_3.frameNStart = frameN;  // exact frame index
      
      text_3.setAutoDraw(true);
    }
    
    
    // if text_3 is active this frame...
    if (text_3.status === PsychoJS.Status.STARTED) {
    }
    
    // check for quit (typically the Esc key)
    if (psychoJS.experiment.experimentEnded || psychoJS.eventManager.getKeys({keyList:['escape']}).length > 0) {
      return quitPsychoJS('The [Escape] key was pressed. Goodbye!', false);
    }
    
    // check if the Routine should terminate
    if (!continueRoutine) {  // a component has requested a forced-end of Routine
      routineForceEnded = true;
      return Scheduler.Event.NEXT;
    }
    
    continueRoutine = false;  // reverts to True if at least one component still running
    for (const thisComponent of estimateComponents)
      if ('status' in thisComponent && thisComponent.status !== PsychoJS.Status.FINISHED) {
        continueRoutine = true;
        break;
      }
    
    // refresh the screen if continuing
    if (continueRoutine) {
      return Scheduler.Event.FLIP_REPEAT;
    } else {
      return Scheduler.Event.NEXT;
    }
  };
}


function estimateRoutineEnd(snapshot) {
  return async function () {
    //--- Ending Routine 'estimate' ---
    for (const thisComponent of estimateComponents) {
      if (typeof thisComponent.setAutoDraw === 'function') {
        thisComponent.setAutoDraw(false);
      }
    }
    psychoJS.experiment.addData('estimate.stopped', globalClock.getTime());
    psychoJS.experiment.addData('type_box.text',type_box.text)
    // store data for psychoJS.experiment (ExperimentHandler)
    psychoJS.experiment.addData('mouse_1.x', mouse_1.x);
    psychoJS.experiment.addData('mouse_1.y', mouse_1.y);
    psychoJS.experiment.addData('mouse_1.leftButton', mouse_1.leftButton);
    psychoJS.experiment.addData('mouse_1.midButton', mouse_1.midButton);
    psychoJS.experiment.addData('mouse_1.rightButton', mouse_1.rightButton);
    psychoJS.experiment.addData('mouse_1.time', mouse_1.time);
    psychoJS.experiment.addData('mouse_1.clicked_name', mouse_1.clicked_name);
    
    // Run 'End Routine' code from code_1
    estimate_value = Number.parseInt(type_box.text);
    psychoJS.experiment.addData("estimate_raw", type_box.text);
    
    // the Routine "estimate" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset();
    
    // Routines running outside a loop should always advance the datafile row
    if (currentLoop === psychoJS.experiment) {
      psychoJS.experiment.nextEntry(snapshot);
    }
    return Scheduler.Event.NEXT;
  }
}


var confidenceMaxDurationReached;
var confidenceMaxDuration;
var confidenceComponents;
function confidenceRoutineBegin(snapshot) {
  return async function () {
    TrialHandler.fromSnapshot(snapshot); // ensure that .thisN vals are up to date
    
    //--- Prepare to start Routine 'confidence' ---
    t = 0;
    frameN = -1;
    continueRoutine = true; // until we're told otherwise
    // keep track of whether this Routine was forcibly ended
    routineForceEnded = false;
    confidenceClock.reset();
    routineTimer.reset();
    confidenceMaxDurationReached = false;
    // update component parameters for each repeat
    slider.reset()
    // setup some python lists for storing info about the mouse_2
    // current position of the mouse:
    mouse_2.x = [];
    mouse_2.y = [];
    mouse_2.leftButton = [];
    mouse_2.midButton = [];
    mouse_2.rightButton = [];
    mouse_2.time = [];
    mouse_2.clicked_name = [];
    gotValidClick = false; // until a click is received
    psychoJS.experiment.addData('confidence.started', globalClock.getTime());
    confidenceMaxDuration = null
    // keep track of which components have finished
    confidenceComponents = [];
    confidenceComponents.push(rating);
    confidenceComponents.push(slider);
    confidenceComponents.push(mouse_2);
    confidenceComponents.push(confi_btn);
    confidenceComponents.push(confi_text);
    
    for (const thisComponent of confidenceComponents)
      if ('status' in thisComponent)
        thisComponent.status = PsychoJS.Status.NOT_STARTED;
    return Scheduler.Event.NEXT;
  }
}


function confidenceRoutineEachFrame() {
  return async function () {
    //--- Loop for each frame of Routine 'confidence' ---
    // get current time
    t = confidenceClock.getTime();
    frameN = frameN + 1;// number of completed frames (so 0 is the first frame)
    // update/draw components on each frame
    
    // *rating* updates
    if (t >= 0.0 && rating.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      rating.tStart = t;  // (not accounting for frame time here)
      rating.frameNStart = frameN;  // exact frame index
      
      rating.setAutoDraw(true);
    }
    
    
    // if rating is active this frame...
    if (rating.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *slider* updates
    if (t >= 0.0 && slider.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      slider.tStart = t;  // (not accounting for frame time here)
      slider.frameNStart = frameN;  // exact frame index
      
      slider.setAutoDraw(true);
    }
    
    
    // if slider is active this frame...
    if (slider.status === PsychoJS.Status.STARTED) {
    }
    
    // *mouse_2* updates
    if (t >= 0.0 && mouse_2.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      mouse_2.tStart = t;  // (not accounting for frame time here)
      mouse_2.frameNStart = frameN;  // exact frame index
      
      mouse_2.status = PsychoJS.Status.STARTED;
      mouse_2.mouseClock.reset();
      prevButtonState = mouse_2.getPressed();  // if button is down already this ISN'T a new click
    }
    
    // if mouse_2 is active this frame...
    if (mouse_2.status === PsychoJS.Status.STARTED) {
      _mouseButtons = mouse_2.getPressed();
      if (!_mouseButtons.every( (e,i,) => (e == prevButtonState[i]) )) { // button state changed?
        prevButtonState = _mouseButtons;
        if (_mouseButtons.reduce( (e, acc) => (e+acc) ) > 0) { // state changed to a new click
          // check if the mouse was inside our 'clickable' objects
          gotValidClick = false;
          mouse_2.clickableObjects = eval(confi_btn)
          ;// make sure the mouse's clickable objects are an array
          if (!Array.isArray(mouse_2.clickableObjects)) {
              mouse_2.clickableObjects = [mouse_2.clickableObjects];
          }
          // iterate through clickable objects and check each
          for (const obj of mouse_2.clickableObjects) {
              if (obj.contains(mouse_2)) {
                  gotValidClick = true;
                  mouse_2.clicked_name.push(obj.name);
              }
          }
          if (!gotValidClick) {
              mouse_2.clicked_name.push(null);
          }
          _mouseXYs = mouse_2.getPos();
          mouse_2.x.push(_mouseXYs[0]);
          mouse_2.y.push(_mouseXYs[1]);
          mouse_2.leftButton.push(_mouseButtons[0]);
          mouse_2.midButton.push(_mouseButtons[1]);
          mouse_2.rightButton.push(_mouseButtons[2]);
          mouse_2.time.push(mouse_2.mouseClock.getTime());
          if (gotValidClick === true) { // end routine on response
            continueRoutine = false;
          }
        }
      }
    }
    // Run 'Each Frame' code from code_2
    var _pj;
    function _pj_snippets(container) {
        function in_es6(left, right) {
            if (((right instanceof Array) || ((typeof right) === "string"))) {
                return (right.indexOf(left) > (- 1));
            } else {
                if (((right instanceof Map) || (right instanceof Set) || (right instanceof WeakMap) || (right instanceof WeakSet))) {
                    return right.has(left);
                } else {
                    return (left in right);
                }
            }
        }
        container["in_es6"] = in_es6;
        return container;
    }
    _pj = {};
    _pj_snippets(_pj);
    if (_pj.in_es6("confi_btn", mouse_2.clicked_name)) {
        if ((slider.rating !== null)) {
            continueRoutine = false;
        }
    }
    
    
    // *confi_btn* updates
    if (t >= 0.0 && confi_btn.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      confi_btn.tStart = t;  // (not accounting for frame time here)
      confi_btn.frameNStart = frameN;  // exact frame index
      
      confi_btn.setAutoDraw(true);
    }
    
    
    // if confi_btn is active this frame...
    if (confi_btn.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *confi_text* updates
    if (t >= 0.0 && confi_text.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      confi_text.tStart = t;  // (not accounting for frame time here)
      confi_text.frameNStart = frameN;  // exact frame index
      
      confi_text.setAutoDraw(true);
    }
    
    
    // if confi_text is active this frame...
    if (confi_text.status === PsychoJS.Status.STARTED) {
    }
    
    // check for quit (typically the Esc key)
    if (psychoJS.experiment.experimentEnded || psychoJS.eventManager.getKeys({keyList:['escape']}).length > 0) {
      return quitPsychoJS('The [Escape] key was pressed. Goodbye!', false);
    }
    
    // check if the Routine should terminate
    if (!continueRoutine) {  // a component has requested a forced-end of Routine
      routineForceEnded = true;
      return Scheduler.Event.NEXT;
    }
    
    continueRoutine = false;  // reverts to True if at least one component still running
    for (const thisComponent of confidenceComponents)
      if ('status' in thisComponent && thisComponent.status !== PsychoJS.Status.FINISHED) {
        continueRoutine = true;
        break;
      }
    
    // refresh the screen if continuing
    if (continueRoutine) {
      return Scheduler.Event.FLIP_REPEAT;
    } else {
      return Scheduler.Event.NEXT;
    }
  };
}


var conf_rating;
function confidenceRoutineEnd(snapshot) {
  return async function () {
    //--- Ending Routine 'confidence' ---
    for (const thisComponent of confidenceComponents) {
      if (typeof thisComponent.setAutoDraw === 'function') {
        thisComponent.setAutoDraw(false);
      }
    }
    psychoJS.experiment.addData('confidence.stopped', globalClock.getTime());
    psychoJS.experiment.addData('slider.response', slider.getRating());
    psychoJS.experiment.addData('slider.rt', slider.getRT());
    // store data for psychoJS.experiment (ExperimentHandler)
    psychoJS.experiment.addData('mouse_2.x', mouse_2.x);
    psychoJS.experiment.addData('mouse_2.y', mouse_2.y);
    psychoJS.experiment.addData('mouse_2.leftButton', mouse_2.leftButton);
    psychoJS.experiment.addData('mouse_2.midButton', mouse_2.midButton);
    psychoJS.experiment.addData('mouse_2.rightButton', mouse_2.rightButton);
    psychoJS.experiment.addData('mouse_2.time', mouse_2.time);
    psychoJS.experiment.addData('mouse_2.clicked_name', mouse_2.clicked_name);
    
    // Run 'End Routine' code from code_2
    conf_rating = slider.getRating();
    psychoJS.experiment.addData("confidence", conf_rating);
    
    // the Routine "confidence" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset();
    
    // Routines running outside a loop should always advance the datafile row
    if (currentLoop === psychoJS.experiment) {
      psychoJS.experiment.nextEntry(snapshot);
    }
    return Scheduler.Event.NEXT;
  }
}


var decisionMaxDurationReached;
var decisionMaxDuration;
var decisionComponents;
function decisionRoutineBegin(snapshot) {
  return async function () {
    TrialHandler.fromSnapshot(snapshot); // ensure that .thisN vals are up to date
    
    //--- Prepare to start Routine 'decision' ---
    t = 0;
    frameN = -1;
    continueRoutine = true; // until we're told otherwise
    // keep track of whether this Routine was forcibly ended
    routineForceEnded = false;
    decisionClock.reset();
    routineTimer.reset();
    decisionMaxDurationReached = false;
    // update component parameters for each repeat
    // setup some python lists for storing info about the mouse_3
    // current position of the mouse:
    mouse_3.x = [];
    mouse_3.y = [];
    mouse_3.leftButton = [];
    mouse_3.midButton = [];
    mouse_3.rightButton = [];
    mouse_3.time = [];
    mouse_3.clicked_name = [];
    gotValidClick = false; // until a click is received
    psychoJS.experiment.addData('decision.started', globalClock.getTime());
    decisionMaxDuration = null
    // keep track of which components have finished
    decisionComponents = [];
    decisionComponents.push(text_choice);
    decisionComponents.push(mouse_3);
    decisionComponents.push(left_box);
    decisionComponents.push(right_box);
    decisionComponents.push(safe);
    decisionComponents.push(risky);
    
    for (const thisComponent of decisionComponents)
      if ('status' in thisComponent)
        thisComponent.status = PsychoJS.Status.NOT_STARTED;
    return Scheduler.Event.NEXT;
  }
}


function decisionRoutineEachFrame() {
  return async function () {
    //--- Loop for each frame of Routine 'decision' ---
    // get current time
    t = decisionClock.getTime();
    frameN = frameN + 1;// number of completed frames (so 0 is the first frame)
    // update/draw components on each frame
    
    // *text_choice* updates
    if (t >= 0.0 && text_choice.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      text_choice.tStart = t;  // (not accounting for frame time here)
      text_choice.frameNStart = frameN;  // exact frame index
      
      text_choice.setAutoDraw(true);
    }
    
    
    // if text_choice is active this frame...
    if (text_choice.status === PsychoJS.Status.STARTED) {
    }
    
    // *mouse_3* updates
    if (t >= 0.0 && mouse_3.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      mouse_3.tStart = t;  // (not accounting for frame time here)
      mouse_3.frameNStart = frameN;  // exact frame index
      
      mouse_3.status = PsychoJS.Status.STARTED;
      mouse_3.mouseClock.reset();
      prevButtonState = mouse_3.getPressed();  // if button is down already this ISN'T a new click
    }
    
    // if mouse_3 is active this frame...
    if (mouse_3.status === PsychoJS.Status.STARTED) {
      _mouseButtons = mouse_3.getPressed();
      if (!_mouseButtons.every( (e,i,) => (e == prevButtonState[i]) )) { // button state changed?
        prevButtonState = _mouseButtons;
        if (_mouseButtons.reduce( (e, acc) => (e+acc) ) > 0) { // state changed to a new click
          // check if the mouse was inside our 'clickable' objects
          gotValidClick = false;
          mouse_3.clickableObjects = eval([left_box, right_box])
          ;// make sure the mouse's clickable objects are an array
          if (!Array.isArray(mouse_3.clickableObjects)) {
              mouse_3.clickableObjects = [mouse_3.clickableObjects];
          }
          // iterate through clickable objects and check each
          for (const obj of mouse_3.clickableObjects) {
              if (obj.contains(mouse_3)) {
                  gotValidClick = true;
                  mouse_3.clicked_name.push(obj.name);
              }
          }
          if (!gotValidClick) {
              mouse_3.clicked_name.push(null);
          }
          _mouseXYs = mouse_3.getPos();
          mouse_3.x.push(_mouseXYs[0]);
          mouse_3.y.push(_mouseXYs[1]);
          mouse_3.leftButton.push(_mouseButtons[0]);
          mouse_3.midButton.push(_mouseButtons[1]);
          mouse_3.rightButton.push(_mouseButtons[2]);
          mouse_3.time.push(mouse_3.mouseClock.getTime());
          if (gotValidClick === true) { // end routine on response
            continueRoutine = false;
          }
        }
      }
    }
    
    // *left_box* updates
    if (t >= 0.0 && left_box.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      left_box.tStart = t;  // (not accounting for frame time here)
      left_box.frameNStart = frameN;  // exact frame index
      
      left_box.setAutoDraw(true);
    }
    
    
    // if left_box is active this frame...
    if (left_box.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *right_box* updates
    if (t >= 0.0 && right_box.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      right_box.tStart = t;  // (not accounting for frame time here)
      right_box.frameNStart = frameN;  // exact frame index
      
      right_box.setAutoDraw(true);
    }
    
    
    // if right_box is active this frame...
    if (right_box.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *safe* updates
    if (t >= 0.0 && safe.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      safe.tStart = t;  // (not accounting for frame time here)
      safe.frameNStart = frameN;  // exact frame index
      
      safe.setAutoDraw(true);
    }
    
    
    // if safe is active this frame...
    if (safe.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *risky* updates
    if (t >= 0.0 && risky.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      risky.tStart = t;  // (not accounting for frame time here)
      risky.frameNStart = frameN;  // exact frame index
      
      risky.setAutoDraw(true);
    }
    
    
    // if risky is active this frame...
    if (risky.status === PsychoJS.Status.STARTED) {
    }
    
    // check for quit (typically the Esc key)
    if (psychoJS.experiment.experimentEnded || psychoJS.eventManager.getKeys({keyList:['escape']}).length > 0) {
      return quitPsychoJS('The [Escape] key was pressed. Goodbye!', false);
    }
    
    // check if the Routine should terminate
    if (!continueRoutine) {  // a component has requested a forced-end of Routine
      routineForceEnded = true;
      return Scheduler.Event.NEXT;
    }
    
    continueRoutine = false;  // reverts to True if at least one component still running
    for (const thisComponent of decisionComponents)
      if ('status' in thisComponent && thisComponent.status !== PsychoJS.Status.FINISHED) {
        continueRoutine = true;
        break;
      }
    
    // refresh the screen if continuing
    if (continueRoutine) {
      return Scheduler.Event.FLIP_REPEAT;
    } else {
      return Scheduler.Event.NEXT;
    }
  };
}


var choice_label;
function decisionRoutineEnd(snapshot) {
  return async function () {
    //--- Ending Routine 'decision' ---
    for (const thisComponent of decisionComponents) {
      if (typeof thisComponent.setAutoDraw === 'function') {
        thisComponent.setAutoDraw(false);
      }
    }
    psychoJS.experiment.addData('decision.stopped', globalClock.getTime());
    // store data for psychoJS.experiment (ExperimentHandler)
    psychoJS.experiment.addData('mouse_3.x', mouse_3.x);
    psychoJS.experiment.addData('mouse_3.y', mouse_3.y);
    psychoJS.experiment.addData('mouse_3.leftButton', mouse_3.leftButton);
    psychoJS.experiment.addData('mouse_3.midButton', mouse_3.midButton);
    psychoJS.experiment.addData('mouse_3.rightButton', mouse_3.rightButton);
    psychoJS.experiment.addData('mouse_3.time', mouse_3.time);
    psychoJS.experiment.addData('mouse_3.clicked_name', mouse_3.clicked_name);
    
    // Run 'End Routine' code from code_3
    try {
        estimate_value = Number.parseFloat(type_box.text);
    } catch(e) {
        estimate_value = null;
    }
    try {
        true_val = Number.parseFloat(true_value);
    } catch(e) {
        true_val = null;
    }
    try {
        thresh = Number.parseFloat(threshold);
    } catch(e) {
        thresh = null;
    }
    abs_error = null;
    correct_response = 0;
    if ((estimate_value !== null)) {
        abs_error = Math.abs((estimate_value - true_val));
        if ((abs_error <= thresh)) {
            correct_response = 1;
        }
    }
    choice_text = mouse_3.clicked_name[0];
    if ((choice_text === "left_box")) {
        choice_label = "safe";
    } else {
        if ((choice_text === "right_box")) {
            choice_label = "risky";
        }
    }
    if ((choice_label === "safe")) {
        earned_points = 20;
    } else {
        if ((correct_response === 1)) {
            earned_points = 80;
        } else {
            earned_points = 0;
        }
    }
    total_points += earned_points;
    console.log("DEBUG TRUE:", true_value, Object.getPrototypeOf(true_value));
    console.log("DEBUG THRESH:", threshold, Object.getPrototypeOf(threshold));
    console.log("DEBUG EST:", estimate_value, Object.getPrototypeOf(estimate_value));
    console.log("DEBUG ERR:", abs_error, Object.getPrototypeOf(abs_error));
    console.log("DEBUG POINT:", earned_points, Object.getPrototypeOf(earned_points));
    psychoJS.experiment.addData("choice_text", choice_text);
    psychoJS.experiment.addData("choice_label", choice_label);
    psychoJS.experiment.addData("estimate_value", estimate_value);
    psychoJS.experiment.addData("estimate_error", abs_error);
    psychoJS.experiment.addData("true_value", true_val);
    psychoJS.experiment.addData("threshold", thresh);
    psychoJS.experiment.addData("correct_response", correct_response);
    psychoJS.experiment.addData("earned_points", earned_points);
    psychoJS.experiment.addData("total_points", total_points);
    
    // the Routine "decision" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset();
    
    // Routines running outside a loop should always advance the datafile row
    if (currentLoop === psychoJS.experiment) {
      psychoJS.experiment.nextEntry(snapshot);
    }
    return Scheduler.Event.NEXT;
  }
}


var feedMaxDurationReached;
var feedMaxDuration;
var feedComponents;
function feedRoutineBegin(snapshot) {
  return async function () {
    TrialHandler.fromSnapshot(snapshot); // ensure that .thisN vals are up to date
    
    //--- Prepare to start Routine 'feed' ---
    t = 0;
    frameN = -1;
    continueRoutine = true; // until we're told otherwise
    // keep track of whether this Routine was forcibly ended
    routineForceEnded = false;
    feedClock.reset(routineTimer.getTime());
    routineTimer.add(5.000000);
    feedMaxDurationReached = false;
    // update component parameters for each repeat
    // Run 'Begin Routine' code from final_code
    checkpoint.text = ("Thank you for participating\n\nYour final score was:" + total_points.toString());
    
    psychoJS.experiment.addData('feed.started', globalClock.getTime());
    feedMaxDuration = null
    // keep track of which components have finished
    feedComponents = [];
    feedComponents.push(checkpoint);
    
    for (const thisComponent of feedComponents)
      if ('status' in thisComponent)
        thisComponent.status = PsychoJS.Status.NOT_STARTED;
    return Scheduler.Event.NEXT;
  }
}


var frameRemains;
function feedRoutineEachFrame() {
  return async function () {
    //--- Loop for each frame of Routine 'feed' ---
    // get current time
    t = feedClock.getTime();
    frameN = frameN + 1;// number of completed frames (so 0 is the first frame)
    // update/draw components on each frame
    
    // *checkpoint* updates
    if (t >= 0.0 && checkpoint.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      checkpoint.tStart = t;  // (not accounting for frame time here)
      checkpoint.frameNStart = frameN;  // exact frame index
      
      checkpoint.setAutoDraw(true);
    }
    
    
    // if checkpoint is active this frame...
    if (checkpoint.status === PsychoJS.Status.STARTED) {
    }
    
    frameRemains = 0.0 + 5 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
    if (checkpoint.status === PsychoJS.Status.STARTED && t >= frameRemains) {
      // keep track of stop time/frame for later
      checkpoint.tStop = t;  // not accounting for scr refresh
      checkpoint.frameNStop = frameN;  // exact frame index
      // update status
      checkpoint.status = PsychoJS.Status.FINISHED;
      checkpoint.setAutoDraw(false);
    }
    
    // check for quit (typically the Esc key)
    if (psychoJS.experiment.experimentEnded || psychoJS.eventManager.getKeys({keyList:['escape']}).length > 0) {
      return quitPsychoJS('The [Escape] key was pressed. Goodbye!', false);
    }
    
    // check if the Routine should terminate
    if (!continueRoutine) {  // a component has requested a forced-end of Routine
      routineForceEnded = true;
      return Scheduler.Event.NEXT;
    }
    
    continueRoutine = false;  // reverts to True if at least one component still running
    for (const thisComponent of feedComponents)
      if ('status' in thisComponent && thisComponent.status !== PsychoJS.Status.FINISHED) {
        continueRoutine = true;
        break;
      }
    
    // refresh the screen if continuing
    if (continueRoutine && routineTimer.getTime() > 0) {
      return Scheduler.Event.FLIP_REPEAT;
    } else {
      return Scheduler.Event.NEXT;
    }
  };
}


function feedRoutineEnd(snapshot) {
  return async function () {
    //--- Ending Routine 'feed' ---
    for (const thisComponent of feedComponents) {
      if (typeof thisComponent.setAutoDraw === 'function') {
        thisComponent.setAutoDraw(false);
      }
    }
    psychoJS.experiment.addData('feed.stopped', globalClock.getTime());
    if (routineForceEnded) {
        routineTimer.reset();} else if (feedMaxDurationReached) {
        feedClock.add(feedMaxDuration);
    } else {
        feedClock.add(5.000000);
    }
    // Routines running outside a loop should always advance the datafile row
    if (currentLoop === psychoJS.experiment) {
      psychoJS.experiment.nextEntry(snapshot);
    }
    return Scheduler.Event.NEXT;
  }
}


var debriefMaxDurationReached;
var debriefMaxDuration;
var debriefComponents;
function debriefRoutineBegin(snapshot) {
  return async function () {
    TrialHandler.fromSnapshot(snapshot); // ensure that .thisN vals are up to date
    
    //--- Prepare to start Routine 'debrief' ---
    t = 0;
    frameN = -1;
    continueRoutine = true; // until we're told otherwise
    // keep track of whether this Routine was forcibly ended
    routineForceEnded = false;
    debriefClock.reset(routineTimer.getTime());
    routineTimer.add(25.000000);
    debriefMaxDurationReached = false;
    // update component parameters for each repeat
    psychoJS.experiment.addData('debrief.started', globalClock.getTime());
    debriefMaxDuration = null
    // keep track of which components have finished
    debriefComponents = [];
    debriefComponents.push(text_2);
    
    for (const thisComponent of debriefComponents)
      if ('status' in thisComponent)
        thisComponent.status = PsychoJS.Status.NOT_STARTED;
    return Scheduler.Event.NEXT;
  }
}


function debriefRoutineEachFrame() {
  return async function () {
    //--- Loop for each frame of Routine 'debrief' ---
    // get current time
    t = debriefClock.getTime();
    frameN = frameN + 1;// number of completed frames (so 0 is the first frame)
    // update/draw components on each frame
    
    // *text_2* updates
    if (t >= 0.0 && text_2.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      text_2.tStart = t;  // (not accounting for frame time here)
      text_2.frameNStart = frameN;  // exact frame index
      
      text_2.setAutoDraw(true);
    }
    
    
    // if text_2 is active this frame...
    if (text_2.status === PsychoJS.Status.STARTED) {
    }
    
    frameRemains = 0.0 + 25 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
    if (text_2.status === PsychoJS.Status.STARTED && t >= frameRemains) {
      // keep track of stop time/frame for later
      text_2.tStop = t;  // not accounting for scr refresh
      text_2.frameNStop = frameN;  // exact frame index
      // update status
      text_2.status = PsychoJS.Status.FINISHED;
      text_2.setAutoDraw(false);
    }
    
    // check for quit (typically the Esc key)
    if (psychoJS.experiment.experimentEnded || psychoJS.eventManager.getKeys({keyList:['escape']}).length > 0) {
      return quitPsychoJS('The [Escape] key was pressed. Goodbye!', false);
    }
    
    // check if the Routine should terminate
    if (!continueRoutine) {  // a component has requested a forced-end of Routine
      routineForceEnded = true;
      return Scheduler.Event.NEXT;
    }
    
    continueRoutine = false;  // reverts to True if at least one component still running
    for (const thisComponent of debriefComponents)
      if ('status' in thisComponent && thisComponent.status !== PsychoJS.Status.FINISHED) {
        continueRoutine = true;
        break;
      }
    
    // refresh the screen if continuing
    if (continueRoutine && routineTimer.getTime() > 0) {
      return Scheduler.Event.FLIP_REPEAT;
    } else {
      return Scheduler.Event.NEXT;
    }
  };
}


function debriefRoutineEnd(snapshot) {
  return async function () {
    //--- Ending Routine 'debrief' ---
    for (const thisComponent of debriefComponents) {
      if (typeof thisComponent.setAutoDraw === 'function') {
        thisComponent.setAutoDraw(false);
      }
    }
    psychoJS.experiment.addData('debrief.stopped', globalClock.getTime());
    if (routineForceEnded) {
        routineTimer.reset();} else if (debriefMaxDurationReached) {
        debriefClock.add(debriefMaxDuration);
    } else {
        debriefClock.add(25.000000);
    }
    // Routines running outside a loop should always advance the datafile row
    if (currentLoop === psychoJS.experiment) {
      psychoJS.experiment.nextEntry(snapshot);
    }
    return Scheduler.Event.NEXT;
  }
}


function importConditions(currentLoop) {
  return async function () {
    psychoJS.importAttributes(currentLoop.getCurrentTrial());
    return Scheduler.Event.NEXT;
    };
}


async function quitPsychoJS(message, isCompleted) {
  // Check for and save orphaned data
  if (psychoJS.experiment.isEntryEmpty()) {
    psychoJS.experiment.nextEntry();
  }
  psychoJS.window.close();
  psychoJS.quit({message: message, isCompleted: isCompleted});
  
  return Scheduler.Event.QUIT;
}
