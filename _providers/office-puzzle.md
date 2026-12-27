---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/office-puzzle/plans/office-puzzle-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/office-puzzle-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/office-puzzle/conformance/office-puzzle-conformance.yml
  title: ''
  type: Conformance
  url: conformance/office-puzzle-conformance.yml
- group: other
  href: https://artifacts.apis.io/office-puzzle/hosts/office-puzzle-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/office-puzzle-hosts.yml
- group: build
  href: https://artifacts.apis.io/office-puzzle/integrations/office-puzzle-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/office-puzzle-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/office-puzzle/vendors/office-puzzle-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/office-puzzle-vendors.yml
- group: auth
  href: https://artifacts.apis.io/office-puzzle/security/office-puzzle-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/office-puzzle-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.officepuzzle.com
- group: company
  title: ''
  type: Blog
  url: https://www.officepuzzle.com/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.officepuzzle.com/release-notes
- group: start
  title: ''
  type: GettingStarted
  url: https://help.officepuzzle.com/getting-started
- group: operate
  title: ''
  type: Support
  url: https://help.officepuzzle.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.officepuzzle.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.officepuzzle.com/sign-up
- group: start
  title: ''
  type: Login
  url: https://www.officepuzzle.com/sign-in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.officepuzzle.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.officepuzzle.com/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/officepuzzle/
created: '2026-12-23'
description: Office Puzzle (Office Puzzle, Inc., Miami, Florida) is an all-in-one practice management platform for Applied Behavior Analysis (ABA) therapy providers, combining clinical data collection, session notes and service plans, scheduling and staff management, Electronic Visit Verification, and integrated insurance billing and claims management, sold at a flat per-user monthly price with all features included. Backed by Arthur Ventures. It publishes no public developer API; its machine-facing surface is the web app, a help center and dated release notes.
image: https://www.officepuzzle.com/hubfs/Final.plain.png
layout: provider
modified: '2026-12-23'
name: Office Puzzle
nav: Providers
network: true
overview: 'Office Puzzle is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Practice Management, ABA Therapy, and Behavioral Health.


  Office Puzzle''s developer surface includes engineering blog, changelog, getting-started guide, support, pricing, signup flow, and 11 more developer resources.'
plans:
- name: Office Puzzle Plans Pricing
  plan_count: 1
  slug: office-puzzle-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 0
  name: Office Puzzle Rate Limits
  slug: office-puzzle-rate-limits
score:
  band: emerging
  composite: 23.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.09
      facet: regulatory
      mean: 12.1
      score: 11.5
      weight: 0.15
    base: 23.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.13
  coverage:
    artifact_dirs: 9
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 48.2
    operational_transparency: 14.3
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 11.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Office Puzzle Domain Security
  slug: office-puzzle-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: office-puzzle
tags:
- Company
- Healthcare
- Practice Management
- ABA Therapy
- Behavioral Health
- Medical Billing
- Electronic Visit Verification
- Software-as-a-Service
website: https://www.officepuzzle.com
---
