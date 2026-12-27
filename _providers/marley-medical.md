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
  type: Website
  url: https://www.marleymedical.com
- group: start
  title: ''
  type: SignUp
  url: https://join.marleymedical.com/
- group: start
  title: ''
  type: Login
  url: https://my.marleymedical.com/
- group: operate
  title: ''
  type: Support
  url: https://marleymedical.zendesk.com/hc/en-us
- group: auth
  href: https://artifacts.apis.io/marley-medical/security/marley-medical-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/marley-medical-domain-security.yml
created: '2026-07-17'
description: Marley Medical is a venture-backed (Andreessen Horowitz / a16z) digital health company that delivers virtual, membership-based medical care to patients directly through a consumer web and mobile experience. Its patient-facing product runs as a web application (member portal at my.marleymedical.com) backed by Google Firebase, fronted by a Webflow marketing site and signup funnel, with member support delivered through Zendesk and transactional email via Mailgun on Google Workspace. As of this enrichment pass Marley Medical operates as a direct-to-consumer telehealth service and does not publish a public developer API, OpenAPI definition, SDKs, or developer portal; this profile captures its verified public web and email infrastructure and its domain-security posture.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/marley-medical.png
layout: provider
modified: '2026-07-20'
name: Marley Medical
nav: Providers
network: true
overview: 'Marley Medical is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Healthcare, Telehealth, and Digital Health.


  Marley Medical''s developer surface includes signup flow, support, and 3 more developer resources.'
random_paper: 14
score:
  band: minimal
  composite: 4.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.65
      facet: regulatory
      mean: 12.1
      score: 1.1
      weight: 0.15
    base: 5.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.23
  coverage:
    artifact_dirs: 2
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 5.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 4.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Marley Medical Domain Security
  slug: marley-medical-domain-security
  summary_line: DMARC
slug: marley-medical
tags:
- Company
- Health
- Healthcare
- Telehealth
- Digital Health
- Virtual Care
- Medical
website: https://www.marleymedical.com
---
