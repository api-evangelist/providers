---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source: []
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 1.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 0
common:
- group: agent
  href: https://artifacts.apis.io/clinc/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/clinc/hosts/clinc-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/clinc-hosts.yml
- group: build
  href: https://artifacts.apis.io/clinc/packages/clinc-packages.yml
  title: ''
  type: SDKs
  url: packages/clinc-packages.yml
- group: docs
  title: ''
  type: Documentation
  url: https://api.clinc.com/platform/documentation/v2/platform_reference/
- group: start
  title: ''
  type: GettingStarted
  url: https://api.clinc.com/platform/documentation/v2/starter_guide/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/clinc
- group: build
  href: https://artifacts.apis.io/clinc/packages/clinc-packages.yml
  title: ''
  type: Packages
  url: packages/clinc-packages.yml
- group: design
  href: https://artifacts.apis.io/clinc/components/clinc-components.yml
  title: ''
  type: Components
  url: components/clinc-components.yml
coverage:
  checked: '2026-12-20'
  detail: 'Marked dead 2026-12-20: clinc.com does not respond; Clinc was reportedly acquired by Barclays in 2022.'
  evidence:
  - status: no response
    url: https://clinc.com
  reason: defunct
  state: none
created: '2026-07-17'
description: 'Clinc is a conversational AI platform for banking and financial services, founded in 2015 in Ann Arbor, Michigan. It provides the Natural Language Understanding (NLU), Natural Language Processing (NLP), and Natural Language Generation (NLG) engine behind virtual assistants and chatbots, and is ASR/TTS-agnostic so it can be connected to phone, mobile, web, or smart-speaker devices. Once a user utterance is converted to text, Clinc''s AI engine interprets intent and calls the appropriate third-party systems (such as an external database) to answer or carry out an action. Clinc has been deployed with customers including USAA, Ford, Barclays, and İşbank, and is backed by Insight Partners, Drive Capital, and eLab Ventures. NOTE — Clinc''s public developer surface (clinc.com and api.clinc.com) is offline as of 2026-07-18: the clinc.com AWS Route53 delegation is dangling and its authoritative nameservers return REFUSED, so the domain resolves SERVFAIL everywhere. The documentation
  and API URLs recorded here are the genuine published locations, recoverable via the Internet Archive.'
image: https://avatars.githubusercontent.com/u/12968087?v=4
layout: provider
modified: '2026-07-18'
name: Clinc
nav: Providers
network: true
overview: 'Clinc is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Conversational AI, Natural Language Processing, Virtual Assistant, and Banking.


  Clinc''s developer surface includes documentation, getting-started guide, and 6 more developer resources.'
random_paper: 1
score:
  band: minimal
  composite: 7.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -3.06
      facet: regulatory
      mean: 20.4
      score: 0.0
      weight: 0.15
    base: 10.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.84
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.7
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 7.8
  provenance:
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
slug: clinc
tags:
- Company
- Conversational AI
- Natural Language Processing
- Virtual Assistant
- Banking
- Financial Services
- Chatbots
- Machine Learning
---
