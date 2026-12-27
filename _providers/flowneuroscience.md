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
  href: https://artifacts.apis.io/flowneuroscience/security/flowneuroscience-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flowneuroscience-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.flowneuroscience.us/
- group: start
  title: ''
  type: SignUp
  url: https://www.flowneuroscience.us/patient-sign-up?hsLang=en-us
- group: start
  title: ''
  type: Login
  url: https://hcp.flowneuroscience.com/
created: '2026-07-17'
description: Flow Neuroscience is a Malmo, Sweden medtech company founded in 2016 by clinical psychologist Daniel Mansson and neuroscientist Erik Rehn. It develops a medically approved, at-home transcranial direct current stimulation (tDCS) headset paired with a behavioral-therapy smartphone app to treat major depressive disorder without medication. Its Flow FL-100 device is CE-marked in the EU and UK and received FDA approval (PMA P230024) as the first at-home tDCS treatment for depression, with a US launch planned for September 2026. Flow is backed by Khosla Ventures and other global investors. This is a consumer and clinical medical-device company; no public developer API, OpenAPI, or developer portal was found during enrichment.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/flowneuroscience.png
layout: provider
modified: '2026-07-19'
name: Flowneuroscience
nav: Providers
network: true
overview: 'Flowneuroscience is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Healthcare, Medical Devices, and Mental Health.


  Flowneuroscience''s developer surface includes signup flow and 3 more developer resources.'
random_paper: 3
score:
  band: minimal
  composite: 5.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.68
      facet: regulatory
      mean: 12.1
      score: 0.9
      weight: 0.15
    base: 6.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.26
  coverage:
    artifact_dirs: 3
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 5.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 0.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/flowneuroscience/flowneuroscience-2026-07-25T214839.png
security:
- kind: domain-security
  name: Flowneuroscience Domain Security
  slug: flowneuroscience-domain-security
  summary_line: TLSv1.3
slug: flowneuroscience
tags:
- Company
- Health
- Healthcare
- Medical Devices
- Mental Health
- Depression
- Neuroscience
- Neurotechnology
- Digital Health
- Medical Technology
website: https://www.flowneuroscience.us/
---
