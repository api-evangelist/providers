---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/verdex/security/verdex-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/verdex-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/verdex/well-known/verdex-security.txt
  title: ''
  type: Security
  url: well-known/verdex-security.txt
- group: company
  title: ''
  type: Website
  url: https://www.verdexai.com/
- group: agent
  href: https://artifacts.apis.io/verdex/llms/verdex-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/verdex-llms.txt
- group: auth
  href: https://artifacts.apis.io/verdex/well-known/verdex-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/verdex-security.txt
- group: agent
  href: https://artifacts.apis.io/verdex/well-known/verdex-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/verdex-well-known.yml
- group: auth
  href: https://artifacts.apis.io/verdex/security/verdex-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/verdex-domain-security.yml
- group: operate
  title: ''
  type: Support
  url: https://www.verdexai.com/#contact
created: '2026-07-17'
description: 'Verdex builds AI for the clinical workflow. Its first product rooms patients and takes their history by voice before the physician walks into the room: the agent gathers and organizes the patient''s story, hands the physician a three-sentence summary, and lands a structured, signable history back in the electronic health record (EHR) the practice already runs. The agent never diagnoses or advises, escalates anything urgent to staff immediately, keeps every line of the note traceable to its source, and is built to be HIPAA compliant. Verdex is aimed at clinicians, practice owners, and health-system teams. The company is an early-stage Y Combinator startup; verdexai.com is a browser-rendered marketing site that publishes machine-readable llms.txt, robots.txt, and a security.txt but does not (yet) expose a public API, developer portal, SDKs, or OpenAPI surface.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/verdex.png
layout: provider
modified: '2026-07-21'
name: Verdex
nav: Providers
network: true
overview: 'Verdex is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Clinical Documentation, Artificial Intelligence, and Voice AI.


  Verdex''s developer surface includes support and 7 more developer resources.'
random_paper: 14
score:
  band: minimal
  composite: 7.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.16
      facet: regulatory
      mean: 12.1
      score: 11.0
      weight: 0.15
    base: 7.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.07
  coverage:
    artifact_dirs: 6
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
    operational_transparency: 9.5
  previous_composite: 7.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 11.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/verdex/verdex-2026-10-11T195038.png
security:
- kind: domain-security
  name: Verdex Domain Security
  slug: verdex-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Verdex Vulnerability Disclosure
  slug: verdex-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: verdex
tags:
- Company
- Healthcare
- Clinical Documentation
- Artificial Intelligence
- Voice AI
- Electronic Health Records
- HIPAA
- Medical Scribe
website: https://www.verdexai.com/
---
