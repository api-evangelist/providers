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
api_count: 1
apis:
- description: Odyssey Education provides educational platform APIs; no public machine‑readable contract was found.
  name: Odyssey Education API
  slug: odyssey-education-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/odyssey-education/security/odyssey-education-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/odyssey-education-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/odyssey-education/well-known/odyssey-education-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/odyssey-education-support-security.txt
- group: auth
  href: https://artifacts.apis.io/odyssey-education/well-known/odyssey-education-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/odyssey-education-security.txt
- group: agent
  href: https://artifacts.apis.io/odyssey-education/well-known/odyssey-education-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/odyssey-education-well-known.yml
- group: other
  href: https://artifacts.apis.io/odyssey-education/hosts/odyssey-education-hosts.yml
  title: ''
  type: Hosts
  url: hosts/odyssey-education-hosts.yml
- group: other
  href: https://artifacts.apis.io/odyssey-education/vendors/odyssey-education-vendors.yml
  title: ''
  type: Vendors
  url: vendors/odyssey-education-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.withodyssey.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://withodyssey.com/terms
- group: operate
  title: ''
  type: Support
  url: https://support.withodyssey.com/en
- group: start
  title: ''
  type: SignUp
  url: https://withodyssey.com/en/auth/register
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://withodyssey.com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://withodyssey.com/en/press
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/withodyssey
- group: auth
  href: https://artifacts.apis.io/odyssey-education/security/odyssey-education-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/odyssey-education-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/odyssey-education/security/odyssey-education-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/odyssey-education-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://withodyssey.com
created: '2026-12-17'
description: Odyssey provides an automated, end‑to‑end school choice platform that connects families with K‑12 school choice programs offering tuition funding and eligible educational resources. It offers a turnkey software solution for state agency partners that automates application and payment processes, and it enables schools, service providers, and scholarship tax credit organizations to manage onboarding, fund management, and order fulfillment. The platform supports compliance, audit trails, and scaling for hundreds of thousands of users across donors, families, schools, and vendors.
layout: provider
modified: '2026-12-17'
name: Odyssey
nav: Providers
network: true
overview: 'Odyssey is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Education, School Choice, K-12, state agency software, and SGO platform.


  Odyssey''s developer surface includes support, signup flow, and 14 more developer resources.'
random_paper: 25
score:
  band: emerging
  composite: 17.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.05
      facet: regulatory
      mean: 18.4
      score: 25.4
      weight: 0.15
    base: 16.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.26
  coverage:
    artifact_dirs: 7
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 66.1
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Odyssey Domain Security
  slug: odyssey-education-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Odyssey Vulnerability Disclosure
  slug: odyssey-education-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: odyssey-education
tags:
- Education
- School Choice
- K-12
- state agency software
- SGO platform
- voucher programs
- tax credit management
website: https://withodyssey.com
---
