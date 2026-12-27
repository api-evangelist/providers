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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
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
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Blog
  url: https://otolithlabs.com/news/
- group: auth
  href: https://artifacts.apis.io/otolith/security/otolith-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/otolith-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://otolithlabs.com/
- group: agent
  href: https://artifacts.apis.io/otolith/llms/otolith-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/otolith-llms.txt
coverage:
  checked: '2026-08-26'
  detail: Otolith Labs makes one prescription physical medical device (the OtoBand vertigo wearable) and its entire web presence is a WordPress marketing, investor and clinical-trial site — there is no developer subdomain (api./app./developer./docs./portal.otolithlabs.com are all NXDOMAIN), no GitHub organization, and the only machine-readable endpoint on the domain is the default WordPress core REST API at /wp-json/, which is CMS scaffolding rather than a product API.
  evidence:
  - status: 404
    url: https://otolithlabs.com/openapi.json
  - status: 404
    url: https://otolithlabs.com/.well-known/agent-card.json
  - status: 404
    url: https://otolithlabs.com/llms.txt
  - status: 404
    url: https://api.github.com/orgs/otolithlabs
  - status: 200
    url: https://otolithlabs.com/wp-json/
  reason: not-a-software-company
  state: none
created: '2026-08-26'
description: 'Otolith Labs, Inc. (trading as Otolith) is a privately held, clinical-stage medical device company headquartered at 200 Massachusetts Ave NW in Washington, D.C., founded in 2015 by Sam Owen and developing a non-invasive wearable headband — the OtoBand — that applies calibrated mechanical vibration to the vestibular system, a technique the company calls non-invasive Vestibular Resonance Therapy (nVRT) or vestibular masking, to reduce the symptoms of chronic vertigo and vestibular migraine without surgery, medication, or patient-specific calibration. The device holds an FDA Breakthrough Device designation, has been evaluated in clinical work spanning 600+ subjects, and is being studied for cybersickness in virtual reality. Otolith Labs is backed by Morningside Ventures, Mark Cuban Companies and a group of ENT physician investors. It is a physical medical device manufacturer: it publishes no public API, developer portal, SDK, or machine-readable specification, and its only web
  surface is a WordPress marketing, investor and clinical-trial site.'
image: https://otolithlabs.com/wp-content/uploads/2022/03/Otolith-Horiztonal-Logo-in-Color-1.webp
layout: provider
modified: '2026-10-06'
name: Otolith
nav: Providers
network: true
overview: 'Otolith is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Medical Devices, Healthcare, Medical Technology, and Wearables.


  Otolith''s developer surface includes engineering blog and 3 more developer resources.'
random_paper: 11
score:
  band: minimal
  composite: 4.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.82
      facet: regulatory
      mean: 12.1
      score: 0.0
      weight: 0.15
    base: 6.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.19
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 4.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/otolith/otolith-2026-09-02T150903.png
security:
- kind: domain-security
  name: Otolith Domain Security
  slug: otolith-domain-security
  summary_line: TLSv1.3 · DMARC
slug: otolith
tags:
- Company
- Medical Devices
- Healthcare
- Medical Technology
- Wearables
- Neurotechnology
- Vestibular Disorders
- Vertigo
- Clinical Trials
- Digital Health
website: https://otolithlabs.com/
---
