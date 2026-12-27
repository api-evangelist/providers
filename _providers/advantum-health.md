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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/advantum-health/well-known/advantum-health-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/advantum-health-support-security.txt
- group: agent
  href: https://artifacts.apis.io/advantum-health/well-known/advantum-health-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/advantum-health-well-known.yml
- group: other
  href: https://artifacts.apis.io/advantum-health/hosts/advantum-health-hosts.yml
  title: ''
  type: Hosts
  url: hosts/advantum-health-hosts.yml
- group: other
  href: https://artifacts.apis.io/advantum-health/vendors/advantum-health-vendors.yml
  title: ''
  type: Vendors
  url: vendors/advantum-health-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://advantumhealth.com/resource-type/news/
- group: other
  title: ''
  type: Leadership
  url: https://advantumhealth.com/department/leadership/
- group: auth
  href: https://artifacts.apis.io/advantum-health/security/advantum-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/advantum-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://advantumhealth.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://advantumhealth.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://advantumhealth.com/user-agreement/
- group: operate
  title: ''
  type: Support
  url: https://support.advantumhealth.com/helpdesk/Tickets/New
- group: company
  title: ''
  type: Blog
  url: https://advantumhealth.com/resource-type/blog/
coverage:
  checked: '2026-11-15'
  detail: Advantum Health provides revenue cycle management services and has no public API documentation.
  evidence:
  - status: 200
    url: https://advantumhealth.com
  reason: not-a-software-company
  state: none
created: '2026-11-15'
description: Advantum Health provides comprehensive revenue cycle management solutions for healthcare providers, leveraging technology and AI to streamline billing, coding, and patient access services. Their platform offers provider enrollment, credentialing, prior authorization, eligibility verification, medical coding, billing, accounts receivable follow‑up, denial management, and consulting services. Advantum Health aims to improve financial performance and operational efficiency for hospitals and clinics across the United States.
image: https://advantumhealth.com/wp-content/uploads/2026/06/social.jpg
layout: provider
modified: '2026-11-15'
name: Advantum Health
nav: Providers
network: true
overview: 'Advantum Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Healthcare, Revenue Cycle Management, Artificial Intelligence, Billing, and Coding.


  Advantum Health''s developer surface includes support, engineering blog, and 10 more developer resources.'
random_paper: 19
score:
  band: emerging
  composite: 12.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.42
      facet: regulatory
      mean: 12.1
      score: 14.9
      weight: 0.15
    base: 12.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.71
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 62.5
    operational_transparency: 9.5
  previous_composite: 12.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 14.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/advantum-health/advantum-health-2026-12-08T091251.png
security:
- kind: domain-security
  name: Advantum Health Domain Security
  slug: advantum-health-domain-security
  summary_line: TLSv1.3 · DMARC
slug: advantum-health
tags:
- Healthcare
- Revenue Cycle Management
- Artificial Intelligence
- Billing
- Coding
website: https://advantumhealth.com/
---
