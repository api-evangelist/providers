---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: ThingSpeak Agentic Access
  operation_count: 21
  slug: thingspeak-agentic-access
  summary_line: 21 operations · 9 acting
api_count: 2
apis:
- baseURL: https://api.thingspeak.com/
  baseurl_source: declared
  conformant_ops: 0
  description: List, create, read, update, and delete ThingSpeak channels — the primary container for time-series IoT data. Each channel holds up to eight numeric fields plus latitude, longitude, elevation, and a st
  name: ThingSpeak Channels API
  phrasing_intents:
  - id: readChannelFeed
    intent: Read all feed entries of a channel
    question: How do I pull every data point from a channel's feed?
  - id: clearChannelFeed
    intent: Clear a channel's feed
    question: How do I wipe all data out of a channel's feed?
  - id: readFieldFeed
    intent: Read feed entries for one field
    question: How do I get the data for just one field of a channel?
  - id: readLastEntry
    intent: Read the most recent feed entry
    question: What was the latest data point recorded in a channel?
  - id: readLastFieldEntry
    intent: Read the most recent entry for one field
    question: What is the latest reading for a specific field?
  - id: readStatusUpdates
    intent: Read a channel's status updates
    question: How do I see the status messages a channel has posted?
  - id: listPublicChannels
    intent: List public channels
    question: Which public channels are tagged with a given tag?
  - id: readChannel
    intent: Read a channel's settings
    question: What are the settings of a channel?
  phrasing_ops: 11
  slug: thingspeak-channels-api
- baseURL: https://api.thingspeak.com/
  baseurl_source: declared
  description: Write a single channel entry via `/update` or push high-volume telemetry via `/channels/{channel_id}/bulk_update.json` (CSV or JSON batches). The write surface is the workhorse of every ThingSpeak dev
  name: ThingSpeak Update API
  phrasing_intents:
  - id: updateChannelFeedGet
    intent: Write a data point to a channel (GET)
    question: How do I send a single sensor reading to a ThingSpeak channel using a GET request?
  - id: updateChannelFeedPost
    intent: Write a data point to a channel (POST)
    question: Is there a POST form-encoded way to write to a channel feed?
  phrasing_ops: 2
  slug: thingspeak-update-api
- baseURL: mqtt3.thingspeak.com
  baseurl_source: declared
  description: Lightweight pub/sub MQTT broker at `mqtt3.thingspeak.com` over TCP (1883), TLS (8883), WebSocket (80), and secure WebSocket (443, path `/mqtt`). Publish to `channels/{channelID}/publish` and subscribe
  name: ThingSpeak MQTT API
  slug: thingspeak-mqtt-api
- description: 'React lets channels react to incoming data — running ThingHTTP requests, MATLAB Analysis snippets, TalkBack commands, or Twitter/Tweet posts when conditions (numeric threshold, string match, no-data) '
  name: ThingSpeak React API
  slug: thingspeak-react-api
- description: Send email alerts from a channel via the alerts API or React, and retrieve alert history. Useful for environmental monitoring, threshold-based warnings, and inactivity notifications.
  name: ThingSpeak Alerts API
  slug: thingspeak-alerts-api
- description: 'Server-rendered chart embeds for any channel/field — line, bar, column, spline — with parameters for color, scale, axis, timezone, title, bgcolor, transparent, and dynamic options. Returns embeddable '
  name: ThingSpeak Charts API
  slug: thingspeak-charts-api
- description: 'Run scheduled or React-triggered MATLAB code against channel data — the differentiator that separates ThingSpeak from generic MQTT brokers. Read channel data with `thingSpeakRead`, write results back '
  name: ThingSpeak MATLAB Analysis API
  slug: thingspeak-matlab-analysis-api
- description: Generate custom plots from MATLAB code and embed them on ThingSpeak channel pages or external dashboards. Supports `plotyy`, `geoplot`, `histogram`, custom colormaps, and any other MATLAB plotting pri
  name: ThingSpeak MATLAB Visualization API
  slug: thingspeak-matlab-visualization-api
- description: Outbound HTTP requests stored as named "ThingHTTP" actions and fired by React, TimeControl, or device pollers. Lets ThingSpeak push data into third-party services (Twilio, IFTTT, custom webhooks) with
  name: ThingSpeak ThingHTTP API
  slug: thingspeak-thinghttp-api
- description: Cron-style scheduler that fires ThingHTTP, TalkBack, or MATLAB Analysis actions at a chosen time, recurring frequency, or after a delay. Pairs with React and TalkBack to close the IoT control loop.
  name: ThingSpeak TimeControl API
  slug: thingspeak-timecontrol-api
- baseURL: https://api.thingspeak.com/
  baseurl_source: declared
  description: The Channels.json API from ThingSpeak — 1 operation(s) for channels.json.
  name: ThingSpeak Channels.json API
  phrasing_intents:
  - id: listChannels
    intent: List my ThingSpeak channels
    question: Which channels do I own on ThingSpeak?
  - id: createChannel
    intent: Create a new channel
    question: How do I create a new channel to hold my IoT channel?
  phrasing_ops: 2
  slug: thingspeak-channels-json-api
- baseURL: https://api.thingspeak.com/
  baseurl_source: declared
  description: The Talkbacks API from ThingSpeak — 3 operation(s) for talkbacks.
  name: ThingSpeak Talkbacks API
  phrasing_intents:
  - id: listCommands
    intent: List pending talkback commands
    question: What commands are waiting in a talkback queue?
  - id: addCommand
    intent: Add a command to a talkback queue
    question: How do I send a command to a device through a talkback?
  - id: executeNextCommand
    intent: Get and dequeue the next talkback command
    question: How does a device fetch the next command from a talkback?
  - id: readCommand
    intent: Read a talkback command
    question: What command is stored at a given talkback command ID?
  - id: updateCommand
    intent: Update a talkback command
    question: Can I change the text of a pending talkback command?
  - id: deleteCommand
    intent: Delete a talkback command
    question: How do I remove a command from a talkback queue?
  phrasing_ops: 6
  slug: thingspeak-talkbacks-api
arazzos:
- description: Upload a batch of cached readings, then read a single field's recent feed.
  name: ThingSpeak Bulk Update and Read Field Feed
  slug: thingspeak-bulk-update-and-read-field-feed-workflow
- description: Clear all feed entries from a channel, then delete the channel itself.
  name: ThingSpeak Decommission Channel
  slug: thingspeak-decommission-channel-workflow
- description: Search public channels by tag, then read the feed of the first match.
  name: ThingSpeak Discover Public Channel and Read Feed
  slug: thingspeak-discover-public-channel-and-read-feed-workflow
- description: Read a channel's settings, then pull an averaged feed over a recent window.
  name: ThingSpeak Inspect Channel and Aggregate Feed
  slug: thingspeak-inspect-channel-and-aggregate-feed-workflow
- description: List the user's channels, then read recent feed entries from the first channel.
  name: ThingSpeak List Channels and Read Feed
  slug: thingspeak-list-channels-and-read-feed-workflow
- description: Write an entry carrying a status message, then read the channel's status update feed.
  name: ThingSpeak Post Status and Read Status Updates
  slug: thingspeak-post-status-and-read-status-updates-workflow
- description: Create a new channel, write an initial entry to it, then read that entry back.
  name: ThingSpeak Provision Channel and Seed First Reading
  slug: thingspeak-provision-channel-and-seed-reading-workflow
- description: Add a command to a TalkBack queue, then dequeue it as a device would.
  name: ThingSpeak Queue and Execute TalkBack Command
  slug: thingspeak-queue-and-execute-talkback-command-workflow
- description: Update a channel's field label, then read the last value for that field.
  name: ThingSpeak Relabel Field and Read Last Field Entry
  slug: thingspeak-relabel-field-and-read-last-field-entry-workflow
- description: Queue a command, revise its text before a device runs it, then read it back.
  name: ThingSpeak Revise Queued TalkBack Command
  slug: thingspeak-revise-queued-talkback-command-workflow
- description: List a TalkBack queue, then delete the first command to keep the queue tidy.
  name: ThingSpeak Sweep Executed TalkBack Commands
  slug: thingspeak-sweep-executed-talkback-commands-workflow
- description: Post a new feed entry via the form-encoded update endpoint, then read the last entry back.
  name: ThingSpeak Write Update and Read Last Entry
  slug: thingspeak-write-update-and-read-last-entry-workflow
artifact_total: 71
asyncapis:
- description: ThingSpeak's MQTT broker at `mqtt3.thingspeak.com`. Devices publish channel updates and subscribe to channel/field feeds using MQTT credentials (Client ID, Username, Password) provisioned in the Thing
  name: ThingSpeak MQTT API
  slug: thingspeak-mqtt-asyncapi
collections:
- collection_type: postman
  name: ThingSpeak Channels API
  slug: postman-thingspeak-channels-api
- collection_type: postman
  name: ThingSpeak Feeds API
  slug: postman-thingspeak-feeds-api
- collection_type: postman
  name: ThingSpeak TalkBack API
  slug: postman-thingspeak-talkback-api
- collection_type: postman
  name: ThingSpeak Update API
  slug: postman-thingspeak-update-api
- collection_type: open
  name: ThingSpeak Channels API
  slug: open-thingspeak-channels-api
- collection_type: open
  name: ThingSpeak Channels Channels.json API
  slug: open-thingspeak-channels-json-api
- collection_type: open
  name: ThingSpeak Feeds API
  slug: open-thingspeak-feeds-api
- collection_type: open
  name: ThingSpeak TalkBack API
  slug: open-thingspeak-talkback-api
- collection_type: open
  name: ThingSpeak Channels Talkbacks API
  slug: open-thingspeak-talkbacks-api
- collection_type: open
  name: ThingSpeak Channels Update API
  slug: open-thingspeak-update-api
common:
- group: agent
  href: https://artifacts.apis.io/thingspeak/agentic-access/thingspeak-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/thingspeak-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/thingspeak/security/thingspeak-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/thingspeak-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/thingspeak/authentication/thingspeak-authentication.yml
  title: ''
  type: Authentication
  url: authentication/thingspeak-authentication.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/thingspeak/overview
- group: design
  href: https://artifacts.apis.io/thingspeak/arazzo/thingspeak-bulk-update-and-read-field-feed-workflow.yml
  title: ThingSpeak Bulk Update and Read Field Feed
  type: Arazzo
  url: arazzo/thingspeak-bulk-update-and-read-field-feed-workflow.yml
- group: design
  href: https://artifacts.apis.io/thingspeak/arazzo/thingspeak-decommission-channel-workflow.yml
  title: ThingSpeak Decommission Channel
  type: Arazzo
  url: arazzo/thingspeak-decommission-channel-workflow.yml
- group: design
  href: https://artifacts.apis.io/thingspeak/arazzo/thingspeak-discover-public-channel-and-read-feed-workflow.yml
  title: ThingSpeak Discover Public Channel and Read Feed
  type: Arazzo
  url: arazzo/thingspeak-discover-public-channel-and-read-feed-workflow.yml
- group: design
  href: https://artifacts.apis.io/thingspeak/arazzo/thingspeak-inspect-channel-and-aggregate-feed-workflow.yml
  title: ThingSpeak Inspect Channel and Aggregate Feed
  type: Arazzo
  url: arazzo/thingspeak-inspect-channel-and-aggregate-feed-workflow.yml
- group: design
  href: https://artifacts.apis.io/thingspeak/arazzo/thingspeak-list-channels-and-read-feed-workflow.yml
  title: ThingSpeak List Channels and Read Feed
  type: Arazzo
  url: arazzo/thingspeak-list-channels-and-read-feed-workflow.yml
- group: design
  href: https://artifacts.apis.io/thingspeak/arazzo/thingspeak-post-status-and-read-status-updates-workflow.yml
  title: ThingSpeak Post Status and Read Status Updates
  type: Arazzo
  url: arazzo/thingspeak-post-status-and-read-status-updates-workflow.yml
- group: design
  href: https://artifacts.apis.io/thingspeak/arazzo/thingspeak-provision-channel-and-seed-reading-workflow.yml
  title: ThingSpeak Provision Channel and Seed First Reading
  type: Arazzo
  url: arazzo/thingspeak-provision-channel-and-seed-reading-workflow.yml
- group: design
  href: https://artifacts.apis.io/thingspeak/arazzo/thingspeak-queue-and-execute-talkback-command-workflow.yml
  title: ThingSpeak Queue and Execute TalkBack Command
  type: Arazzo
  url: arazzo/thingspeak-queue-and-execute-talkback-command-workflow.yml
- group: design
  href: https://artifacts.apis.io/thingspeak/arazzo/thingspeak-relabel-field-and-read-last-field-entry-workflow.yml
  title: ThingSpeak Relabel Field and Read Last Field Entry
  type: Arazzo
  url: arazzo/thingspeak-relabel-field-and-read-last-field-entry-workflow.yml
- group: design
  href: https://artifacts.apis.io/thingspeak/arazzo/thingspeak-revise-queued-talkback-command-workflow.yml
  title: ThingSpeak Revise Queued TalkBack Command
  type: Arazzo
  url: arazzo/thingspeak-revise-queued-talkback-command-workflow.yml
- group: design
  href: https://artifacts.apis.io/thingspeak/arazzo/thingspeak-sweep-executed-talkback-commands-workflow.yml
  title: ThingSpeak Sweep Executed TalkBack Commands
  type: Arazzo
  url: arazzo/thingspeak-sweep-executed-talkback-commands-workflow.yml
- group: design
  href: https://artifacts.apis.io/thingspeak/arazzo/thingspeak-write-update-and-read-last-entry-workflow.yml
  title: ThingSpeak Write Update and Read Last Entry
  type: Arazzo
  url: arazzo/thingspeak-write-update-and-read-last-entry-workflow.yml
- group: start
  title: ThingSpeak Portal
  type: Portal
  url: https://thingspeak.mathworks.com/
- group: docs
  title: ThingSpeak Documentation
  type: Documentation
  url: https://www.mathworks.com/help/thingspeak/
- group: docs
  title: REST API Reference
  type: Documentation
  url: https://www.mathworks.com/help/thingspeak/rest-api.html
- group: docs
  title: MQTT API Reference
  type: Documentation
  url: https://www.mathworks.com/help/thingspeak/mqtt-api.html
- group: start
  title: Get Started with ThingSpeak
  type: GettingStarted
  url: https://www.mathworks.com/help/thingspeak/get-started-with-thingspeak.html
- group: start
  title: Sign In
  type: Signup
  url: https://thingspeak.mathworks.com/login
- group: start
  title: Create MathWorks Account
  type: Signup
  url: https://www.mathworks.com/mwaccount/register
- group: commercial
  title: Pricing
  type: Pricing
  url: https://thingspeak.mathworks.com/prices
- group: commercial
  title: Licensing FAQ
  type: TermsOfService
  url: https://thingspeak.mathworks.com/pages/license_faq
- group: commercial
  title: MathWorks Policies
  type: TermsOfService
  url: https://www.mathworks.com/company/aboutus/policies_statements/
- group: commercial
  title: Privacy Policy
  type: PrivacyPolicy
  url: https://www.mathworks.com/company/aboutus/policies_statements/privacy-policy.html
- group: operate
  title: Support
  type: Support
  url: https://www.mathworks.com/support/contact_us.html
- group: build
  title: MathWorks on GitHub
  type: GitHubOrganization
  url: https://github.com/mathworks
- group: build
  title: thingspeak-arduino
  type: SDKs
  url: https://github.com/mathworks/thingspeak-arduino
- group: build
  title: thingspeak-particle
  type: SDKs
  url: https://github.com/mathworks/thingspeak-particle
- group: build
  title: ThingSpeak Support from Desktop MATLAB
  type: SDKs
  url: https://www.mathworks.com/matlabcentral/fileexchange/52244-thingspeak-support-from-desktop-matlab
- group: learn
  title: Arduino Tutorial
  type: Tutorials
  url: https://www.mathworks.com/help/thingspeak/use-arduino-client-to-publish-to-a-channel.html
- group: learn
  title: Raspberry Pi Tutorials
  type: Tutorials
  url: https://www.mathworks.com/help/thingspeak/raspberry-pi-tutorials.html
- group: learn
  title: ESP32 Tutorials
  type: Tutorials
  url: https://www.mathworks.com/help/thingspeak/esp32-tutorials.html
- group: learn
  title: ESP8266 Tutorials
  type: Tutorials
  url: https://www.mathworks.com/help/thingspeak/esp8266-tutorials.html
- group: learn
  title: Particle Tutorials
  type: Tutorials
  url: https://www.mathworks.com/help/thingspeak/particle-photon-tutorials.html
- group: operate
  title: MATLAB Answers — ThingSpeak
  type: Forums
  url: https://www.mathworks.com/matlabcentral/answers/index?term=tag%3Athingspeak
- group: operate
  title: IoT Contest
  type: Community
  url: https://www.mathworks.com/matlabcentral/communitycontests/contests/4/entries
- group: company
  title: MathWorks IoT Blog
  type: Blog
  url: https://blogs.mathworks.com/iot/
- group: other
  title: ThingSpeak Product Page
  type: ProductPage
  url: https://www.mathworks.com/products/thingspeak.html
- group: company
  title: MathWorks on LinkedIn
  type: LinkedIn
  url: https://www.linkedin.com/company/the-mathworks_2/
- group: other
  title: MATLAB on X
  type: X
  url: https://x.com/MATLAB
- group: learn
  title: MATLAB on YouTube
  type: YouTube
  url: https://www.youtube.com/user/MATLAB
- group: commercial
  title: ''
  type: Plans
  url: https://plans/thingspeak-plans-pricing.yml
- group: operate
  title: ''
  type: RateLimits
  url: https://rate-limits/thingspeak-rate-limits.yml
- group: commercial
  title: ''
  type: FinOps
  url: https://finops/thingspeak-finops.yml
- group: commercial
  href: https://artifacts.apis.io/thingspeak/terms/thingspeak-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/thingspeak-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/thingspeak/eligibility/thingspeak-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/thingspeak-eligibility.yml
created: '2026-05-25T00:00:00.000Z'
description: ThingSpeak is an IoT analytics platform from MathWorks that lets devices aggregate, visualize, and analyze live data streams in the cloud. Devices push telemetry to channels via a REST update endpoint or the `mqtt3.thingspeak.com` MQTT broker, and the platform layers in MATLAB Analysis for compute, MATLAB Visualizations for plotting, React for rules, TalkBack for cloud-to-device commands, ThingHTTP for outbound webhooks, and TimeControl for scheduling. ThingSpeak is the only mainstream IoT platform with first-class MATLAB and Simulink integration, making it widely used in academic research, environmental monitoring, smart agriculture, and energy applications. Compatible with Arduino, ESP8266/ESP32, Raspberry Pi, Particle, LoRaWAN gateways, and industrial controllers.
examples:
- key_count: 2
  name: ThingSpeak Bulk Update Example
  slug: thingspeak-bulk-update-example
- key_count: 6
  name: ThingSpeak Mqtt Publish Example
  slug: thingspeak-mqtt-publish-example
- key_count: 2
  name: ThingSpeak Read Channel Feed Example
  slug: thingspeak-read-channel-feed-example
- key_count: 2
  name: ThingSpeak Talkback Execute Example
  slug: thingspeak-talkback-execute-example
- key_count: 2
  name: ThingSpeak Update Channel Example
  slug: thingspeak-update-channel-example
features:
- IoT analytics platform from MathWorks integrating natively with MATLAB and Simulink
- Channels with up to eight numeric fields plus latitude, longitude, elevation, and status string
- REST API over `api.thingspeak.com` for channel CRUD, feed read/write, and bulk updates
- MQTT broker at `mqtt3.thingspeak.com` on ports 1883 / 8883 / 80 / 443 (WebSocket path `/mqtt`)
- MATLAB Analysis app for scheduled/triggered compute against channel data
- MATLAB Visualizations app for custom embeddable plots
- React app providing a rules engine triggered by channel data conditions
- TalkBack queue for asynchronous cloud-to-device command delivery
- ThingHTTP for outbound webhooks to third-party services
- TimeControl scheduler (cron-like) for periodic actions
- Server-rendered chart embeds via the Charts API
- Email alerts via the Alerts surface
- Public and private channels with read/write API keys
- Bulk update endpoint for high-volume devices (JSON and CSV batches)
- Native client libraries for Arduino, ESP8266, ESP32, and Particle
- Free tier (~3M messages/year) plus Standard, Home, Academic, and Student licenses
- 33M messages/year per paid unit (~90,400 messages/day)
- Inactivity monitoring and last-entry timestamps for device health
- Sharing channels publicly via read-only links and embedding charts in third-party sites
finops:
- has_sources: true
  method: derived
  name: ThingSpeak Finops
  primary_unit: ''
  service_category: ''
  slug: thingspeak-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/thingspeak.png
json_schemas:
- name: ThingSpeak Channel
  property_count: 21
  slug: thingspeak-channel
- name: ThingSpeak Feed Entry
  property_count: 14
  slug: thingspeak-feed
jsonld:
- class_count: 26
  name: Thingspeak Context
  property_count: 3
  slug: thingspeak-context
layout: provider
modified: '2026-05-25'
name: ThingSpeak
nav: Providers
network: true
overview: 'ThingSpeak publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Channels API, Update API, MQTT API, and 9 more. Tagged areas include IoT, Analytics, Time Series, MQTT, and MATLAB.


  The ThingSpeak catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 3 Spectral governance rulesets.


  ThingSpeak''s developer surface includes authentication, developer portal, documentation, getting-started guide, signup flow, pricing, support, and 42 more developer resources.'
plans:
- name: ThingSpeak Plans Pricing
  plan_count: 5
  slug: thingspeak-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 8
  name: ThingSpeak Rate Limits
  slug: thingspeak-rate-limits
rules:
- authorship: generated
  effective_rule_count: 34
  extends:
  - spectral:asyncapi
  name: ThingSpeak — asyncapi rules
  rule_count: 7
  severity_counts:
    error: 0
    hint: 0
    info: 0
    warn: 7
  slug: thingspeak-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: ThingSpeak — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: thingspeak-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 46
  extends:
  - spectral:oas
  name: ThingSpeak API Rules
  rule_count: 5
  severity_counts:
    error: 1
    hint: 0
    info: 1
    warn: 3
  slug: thingspeak-rules
score:
  band: developing
  composite: 52.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.82
  coverage:
    artifact_dirs: 26
    catalog_earned: 69.9
    catalog_earned_first_party: 12.0
    catalog_gap: 45.1
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 13.6
    contract_quality: 64.6
    developer_ergonomics: 66.3
    discoverability: 66.1
    operational_transparency: 11.9
  previous_composite: 52.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/thingspeak/thingspeak-2026-06-20T195303.png
security:
- kind: authentication
  name: ThingSpeak Authentication
  slug: thingspeak-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: ThingSpeak Domain Security
  slug: thingspeak-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: thingspeak
tags:
- IoT
- Analytics
- Time Series
- MQTT
- MATLAB
- Sensors
- Telemetry
- Real-Time
website: https://thingspeak.mathworks.com/
---
