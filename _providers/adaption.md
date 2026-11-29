---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    pagination_ratio: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.2
  scored_at: '2026-11-28'
api_count: 1
apis:
- baseURL: https://api.prod.adaptionlabs.ai
  baseurl_source: declared
  description: Create, list, run, evaluate, download, and publish adaptive datasets.
  name: Adaption Datasets API
  slug: adaption-datasets-api
- baseURL: https://api.prod.adaptionlabs.ai
  baseurl_source: declared
  description: Pre-signed direct-to-S3 upload lifecycle for file-sourced datasets.
  name: Adaption Upload API
  slug: adaption-upload-api
artifact_total: 6
collections:
- collection_type: open
  name: Adaption Adaptive Data Datasets API
  slug: open-adaption-datasets-api
- collection_type: open
  name: Adaption Adaptive Data Datasets Upload API
  slug: open-adaption-upload-api
common:
- group: other
  href: https://artifacts.apis.io/adaption/capabilities/adaption-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/adaption-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.adaptionlabs.ai/
- group: auth
  href: https://artifacts.apis.io/adaption/security/adaption-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/adaption-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.adaptionlabs.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.adaptionlabs.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.adaptionlabs.ai/api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.adaptionlabs.ai/introduction/getting-started
- group: company
  title: ''
  type: Blog
  url: https://adaptionlabs.ai/blog
- group: start
  title: ''
  type: SignUp
  url: https://www.adaptionlabs.ai/app/auth
- group: start
  title: ''
  type: Login
  url: https://www.adaptionlabs.ai/app/auth
- group: operate
  title: ''
  type: Support
  url: https://discord.gg/sHhG8kwVav
- group: commercial
  title: ''
  type: TermsOfService
  url: https://adaptionlabs.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://adaptionlabs.ai/privacy-policy
created: '2026-07-17'
description: Adaption (Adaption Labs) is a San Francisco AI research company building adaptive, continuously-learning AI systems rather than relying on ever-larger static models. Founded in 2026 by former Cohere leaders Sara Hooker and Sudip Roy, it exited stealth with a $50M seed round led by Emergence Capital. Its first product, Adaptive Data, exposes a REST API and official Python SDK to ingest, adapt, evaluate, and export model-ready training datasets — folding data-optimization techniques usually reserved for frontier labs into a self-serve workflow for everyday teams.
image: https://adaptionlabs.ai/opengraph-image.jpg?opengraph-image.28ce77cd.jpg
layout: provider
modified: '2026-07-17'
name: Adaption
nav: Providers
network: true
overview: 'Adaption publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Datasets API and Upload API. Tagged areas include Company, Artificial Intelligence, Machine Learning, Training Data, and Datasets.


  The Adaption catalog on APIs.io includes 1 Spectral governance ruleset.


  Adaption''s developer surface includes documentation, API reference, getting-started guide, engineering blog, signup flow, support, and 7 more developer resources.'
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Adaption API Rules
  rule_count: 58
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 2
  slug: adaption-rules
score:
  band: thin
  composite: 35.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.17
      facet: regulatory
      mean: 15.1
      score: 7.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.41
  coverage:
    artifact_dirs: 24
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 13.6
    contract_quality: 55.0
    developer_ergonomics: 45.2
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 35.4
  provenance:
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.3
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/adaption/adaption-2026-07-25T181551.png
security:
- kind: domain-security
  name: Adaption Domain Security
  slug: adaption-domain-security
  summary_line: TLSv1.2 · DMARC
slug: adaption
tags:
- Company
- Artificial Intelligence
- Machine Learning
- Training Data
- Datasets
- Data Augmentation
- LLM
- Model Training
- Developer Tools
website: https://www.adaptionlabs.ai/
---
