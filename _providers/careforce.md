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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/careforce/security/careforce-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/careforce-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://careforce.ai/
- group: company
  title: ''
  type: Blog
  url: https://careforce.ai/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://careforce.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://careforce.ai/terms
- group: commercial
  href: https://artifacts.apis.io/careforce/terms/careforce-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/careforce-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/careforce/eligibility/careforce-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/careforce-eligibility.yml
created: '2026-07-17'
description: Careforce (Helpcare AI, Inc., d/b/a Careforce) provides an autonomous AI workforce platform for healthcare operations. Its AI agents — Angelica, a care coordinator handling preventive-care outreach, appointment scheduling, reminders, and referral management, and David, a data analyst that pulls and analyzes patient data across EHR and portal systems — integrate with 30+ healthcare platforms including Epic, Cerner, Athenahealth, and NextGen to close care gaps and reduce staff workload. Backed by CRV. Careforce consumes third-party healthcare APIs rather than publishing a public developer API; no public developer portal, OpenAPI, or SDKs were found.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/careforce.png
layout: provider
modified: '2026-07-18'
name: Careforce
nav: Providers
network: true
overview: 'Careforce is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Artificial Intelligence, Agents, and Care Coordination.


  Careforce''s developer surface includes engineering blog and 6 more developer resources.'
random_paper: 18
score:
  band: minimal
  composite: 9.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.46
      facet: regulatory
      mean: 12.1
      score: 9.0
      weight: 0.15
    base: 9.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.5
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 9.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/careforce/careforce-2026-07-25T204543.png
security:
- kind: domain-security
  name: Careforce Domain Security
  slug: careforce-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: careforce
tags:
- Company
- Healthcare
- Artificial Intelligence
- Agents
- Care Coordination
- Automation
- EHR Integration
- Patient Outreach
website: https://careforce.ai/
---
