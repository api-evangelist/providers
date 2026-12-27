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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Gratia Health provides a workforce activation platform for hospitals, but no public machine‑readable API contract was found.
  name: Gratia Health API
  slug: gratia-health-api
artifact_total: 2
common:
- group: company
  title: ''
  type: Blog
  url: https://www.gratiahealth.com/blog/nurses-week-honoring-those-who-make-healthcare-work
- group: agent
  href: https://artifacts.apis.io/gratia-health/well-known/gratia-health-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gratia-health-well-known.yml
- group: other
  href: https://artifacts.apis.io/gratia-health/hosts/gratia-health-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gratia-health-hosts.yml
- group: other
  href: https://artifacts.apis.io/gratia-health/vendors/gratia-health-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gratia-health-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://app.gratiahealth.com/signin
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/gratiahealth
- group: auth
  href: https://artifacts.apis.io/gratia-health/security/gratia-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gratia-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.gratiahealth.com
- group: start
  title: ''
  type: GettingStarted
  url: https://www.gratiahealth.com/book-a-call
- group: operate
  title: ''
  type: Support
  url: https://www.gratiahealth.com/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.gratiahealth.com/legal/website-terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.gratiahealth.com/legal/website-privacy-policy
- group: other
  title: ''
  type: CookiePolicy
  url: https://www.gratiahealth.com/legal/website-cookie-policy
coverage:
  checked: '2026-12-03'
  detail: Main website renders content via JavaScript, preventing automated extraction of a machine‑readable API spec.
  evidence:
  - status: 200
    url: https://www.gratiahealth.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-02'
description: Gratia Health provides a workforce activation platform for hospitals that uses real‑time recognition, gamified challenges, and peer connections to engage frontline caregivers. The mobile web‑based app aims to improve nurse retention, protocol recall, and patient experience by fostering a culture of visible appreciation and competition on the care floor.
layout: provider
modified: '2026-12-02'
name: Gratia Health
nav: Providers
network: true
overview: 'Gratia Health is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Workforce, Engagement, and Platform.


  Gratia Health''s developer surface includes engineering blog, getting-started guide, support, and 10 more developer resources.'
random_paper: 27
score:
  band: emerging
  composite: 15.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 12.1
      score: 13.1
      weight: 0.15
    base: 15.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.39
  coverage:
    artifact_dirs: 10
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 53.6
    operational_transparency: 4.8
  previous_composite: 15.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gratia-health/gratia-health-2026-12-08T213139.png
security:
- kind: domain-security
  name: Gratia Health Domain Security
  slug: gratia-health-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: gratia-health
tags:
- Company
- Healthcare
- Workforce
- Engagement
- Platform
website: https://www.gratiahealth.com
---
