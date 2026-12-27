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
    mcp_server: verified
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
  score: 26.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://goboon.co
- group: company
  title: ''
  type: Blog
  url: https://www.goboon.co/blog
- group: start
  title: ''
  type: Login
  url: https://www.goboon.co/login
- group: operate
  title: ''
  type: Support
  url: mailto:support@goboon.co
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.goboon.co/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.goboon.co/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.goboon.co
- group: auth
  title: ''
  type: Compliance
  url: https://www.goboon.co/security
- group: design
  href: https://artifacts.apis.io/boon/conformance/boon-conformance.yml
  title: ''
  type: Conformance
  url: conformance/boon-conformance.yml
- group: auth
  href: https://artifacts.apis.io/boon/security/boon-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/boon-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/boon/security/boon-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/boon-domain-security.yml
- group: design
  href: https://artifacts.apis.io/boon/lifecycle/boon-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/boon-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/boon/compliance/boon-compliance.yml
  title: ''
  type: Attestations
  url: compliance/boon-compliance.yml
created: '2026-07-17'
description: Boon is an agile referral hiring platform that helps organizations source talent through employee, vendor, customer, and external referral networks. Using AI-driven semantic matching and proactive referral requests, Boon surfaces hidden candidates, manages reward and gamification programs, and syncs with existing HR/ATS tech stacks (Workday, Greenhouse, Lever, iCIMS, Ashby, JazzHR, Slack, Teams, and 50+ others). Founded in 2014 and backed by 500 Global and Redpoint Ventures, Boon markets faster time-to-hire and lower cost-per-hire through community-driven recruiting. This profile was seeded from VC portfolio data and enriched by the API Evangelist pipeline; Boon exposes a private integration API (api.goboon.co) but publishes no public OpenAPI or developer portal.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/boon.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.goboon.co over HTTP.
  name: Boon MCP Server
  slug: boon
modified: '2026-07-18'
name: Boon
nav: Providers
network: true
overview: 'Boon is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Human Resources, Recruiting, Hiring, and Referrals.


  Boon''s developer surface includes engineering blog, support, and 11 more developer resources.'
random_paper: 30
score:
  band: emerging
  composite: 20.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 18.8
      score: 18.9
      weight: 0.15
    base: 20.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.84
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 58.3
    operational_transparency: 19.0
  previous_composite: 20.8
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 18.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/boon/boon-2026-07-25T203618.png
security:
- kind: domain-security
  name: Boon Domain Security
  slug: boon-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Boon Trust Center
  slug: boon-trust-center
  summary_line: ISO 27001, GDPR
slug: boon
tags:
- Company
- Human Resources
- Recruiting
- Hiring
- Referrals
- Talent Acquisition
website: https://goboon.co
---
