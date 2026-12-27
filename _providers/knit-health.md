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
- group: auth
  href: https://artifacts.apis.io/knit-health/security/knit-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/knit-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.knit.health/
- group: company
  title: ''
  type: Blog
  url: https://www.knit.health/blog
- group: operate
  title: ''
  type: Contact
  url: https://www.knit.health/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.knit.health/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/knit-health-technologies
- group: other
  title: ''
  type: UseCases
  url: https://www.knit.health/#use-cases
- group: other
  title: ''
  type: Models
  url: https://www.knit.health/ai
- group: company
  title: ''
  type: Careers
  url: https://job-boards.greenhouse.io/knithealth
- group: agent
  href: https://artifacts.apis.io/knit-health/llms/knit-health-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/knit-health-llms.txt
- group: other
  href: https://artifacts.apis.io/knit-health/privacy/knit-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/knit-health-privacy-policy.yml
created: '2026-07-17'
description: 'Knit Health Technologies, Inc. is a healthcare AI company spun out of the University of California, Berkeley, building what it calls a Large Clinical Behavior Model (LCBM) — a healthcare-native intelligence layer trained on real clinical decision patterns rather than text alone. Where conventional clinical AI is built on large language models trained on medical literature, Knit learns from the actions of practicing clinicians captured in electronic medical records: referral decisions, scheduling behavior, patient routing, discharge timing, and care coordination. The model is trained on Truveta EMR data representing more than 130 million patients across 30 U.S. health systems, using deep reinforcement learning, causal inference, and behavioral cloning, then fine-tuned to an individual health system''s own practice patterns. Knit sells to health systems as an enterprise intelligence platform spanning intelligent specialist routing, predictive patient flow, optimized care team
  allocation, clinical variation insight, and proactive care recommendations. The company launched from stealth in May 2026 with an $11.6M seed round co-led by Uncork Capital and Frist Cressey Ventures, following a pre-seed led by Moxxie Ventures with Coalition Operators. Knit states that its engineers work alongside customer teams to design and deploy APIs tailored to each health system; as of this profile there is no public developer portal, API documentation, or self-serve API surface.'
image: https://cdn.prod.website-files.com/69a5d08b91d4e7178ca8b64b/69bc3d66a177838f0883c144_WEBCLIP.png
layout: provider
modified: '2026-07-19'
name: Knit Health
nav: Providers
network: true
overview: 'Knit Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Healthcare, Artificial Intelligence, and Machine Learning.


  Knit Health''s developer surface includes engineering blog and 10 more developer resources.'
random_paper: 33
score:
  band: minimal
  composite: 7.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.14
      facet: regulatory
      mean: 12.1
      score: 4.5
      weight: 0.15
    base: 8.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.96
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 7.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 4.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/knit-health/knit-health-2026-07-25T223958.png
security:
- kind: domain-security
  name: Knit Health Domain Security
  slug: knit-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: knit-health
tags:
- Company
- Health
- Healthcare
- Artificial Intelligence
- Machine Learning
- Clinical Intelligence
- Electronic Health Records
- Health Systems
- Care Coordination
- Enterprise
website: https://www.knit.health/
---
