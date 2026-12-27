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
artifact_total: 3
common:
- group: auth
  title: ''
  type: Compliance
  url: https://trust.fadv.com/
- group: auth
  href: https://artifacts.apis.io/first-advantage/security/first-advantage-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/first-advantage-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/first-advantage/llms/first-advantage-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/first-advantage-llms.txt
- group: auth
  href: https://artifacts.apis.io/first-advantage/well-known/first-advantage-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/first-advantage-security.txt
- group: agent
  href: https://artifacts.apis.io/first-advantage/well-known/first-advantage-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/first-advantage-well-known.yml
- group: other
  href: https://artifacts.apis.io/first-advantage/hosts/first-advantage-hosts.yml
  title: ''
  type: Hosts
  url: hosts/first-advantage-hosts.yml
- group: other
  href: https://artifacts.apis.io/first-advantage/vendors/first-advantage-vendors.yml
  title: ''
  type: Vendors
  url: vendors/first-advantage-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://fadv.com/news/register-for-back-to-basics-screening-compliance-summer-wrap-up-webinar-aug-30/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fadv.com/privacy-center/
- group: company
  title: ''
  type: Newsroom
  url: https://fadv.com/news/napbs-accredited/
- group: docs
  title: ''
  type: Documentation
  url: https://help.fadv.com/
- group: auth
  href: https://artifacts.apis.io/first-advantage/security/first-advantage-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/first-advantage-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/first-advantage/security/first-advantage-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/first-advantage-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/first-advantage/security/first-advantage-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/first-advantage-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fadv.com
coverage:
  checked: '2026-10-14'
  detail: The developer portal at https://help.fadv.com redirects to a JavaScript‑rendered support site with no machine‑readable OpenAPI, GraphQL or AsyncAPI specifications.
  evidence:
  - status: 301
    url: https://help.fadv.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-14'
description: First Advantage provides global background check and screening solutions for employers, candidates, and customers. Their platform offers identity verification, criminal record searches, employment tax credit screening, and industry-specific background checks, helping organizations mitigate risk and build workforce trust across the employee lifecycle.
image: https://fadv.com/wp-content/uploads/Hero-4x.png
layout: provider
modified: '2026-10-14'
name: First Advantage
nav: Providers
network: true
overview: 'First Advantage is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Background Checks, Screening, Identity Verification, and Employment.


  First Advantage''s developer surface includes signup flow, documentation, and 13 more developer resources.'
random_paper: 16
score:
  band: emerging
  composite: 17.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.26
      facet: regulatory
      mean: 18.8
      score: 27.2
      weight: 0.15
    base: 16.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.53
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 67.9
    operational_transparency: 9.5
  previous_composite: 17.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 27.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/first-advantage/first-advantage-2026-11-03T132104.png
security:
- kind: domain-security
  name: First Advantage Domain Security
  slug: first-advantage-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: First Advantage Vulnerability Disclosure
  slug: first-advantage-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: First Advantage Trust Center
  slug: first-advantage-trust-center
  summary_line: SOC 2, ISO 27001
slug: first-advantage
tags:
- Company
- Background Checks
- Screening
- Identity Verification
- Employment
website: https://fadv.com
---
