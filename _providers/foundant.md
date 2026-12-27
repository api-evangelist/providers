---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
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
    consent_identity: signal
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
  score: 7.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  title: ''
  type: Compliance
  url: https://trust.foundant.com/
- group: design
  href: https://artifacts.apis.io/foundant/conformance/foundant-conformance.yml
  title: ''
  type: Conformance
  url: conformance/foundant-conformance.yml
- group: agent
  href: https://artifacts.apis.io/foundant/llms/foundant-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/foundant-llms.txt
- group: agent
  href: https://artifacts.apis.io/foundant/well-known/foundant-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/foundant-well-known.yml
- group: other
  href: https://artifacts.apis.io/foundant/hosts/foundant-hosts.yml
  title: ''
  type: Hosts
  url: hosts/foundant-hosts.yml
- group: other
  href: https://artifacts.apis.io/foundant/vendors/foundant-vendors.yml
  title: ''
  type: Vendors
  url: vendors/foundant-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://support.foundant.com/hc/en-us
- group: operate
  title: ''
  type: StatusPage
  url: https://status.foundant.com/
- group: auth
  title: ''
  type: Security
  url: https://www.foundant.com/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.foundant.com/privacy-notice/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.foundant.com/products/foundation-management-software/pricing/
- group: company
  title: ''
  type: Newsroom
  url: https://resources.foundant.com/news
- group: start
  title: ''
  type: Login
  url: https://www.foundant.com/products/login/
- group: company
  title: ''
  type: Blog
  url: https://resources.foundant.com/blog
- group: docs
  title: ''
  type: Documentation
  url: https://dev.foundant.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Foundant
- group: auth
  href: https://artifacts.apis.io/foundant/security/foundant-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/foundant-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/foundant/security/foundant-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/foundant-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.foundant.com
coverage:
  checked: '2026-12-16'
  detail: The provider's documentation and attempted OpenAPI endpoint return HTML/JS shells, with no machine‑readable spec discovered.
  evidence:
  - status: 200
    url: https://info.foundant.com/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-16'
description: Foundant provides software solutions for foundations and social good organizations, improving grant management, scholarship management, fund accounting, and donor engagement. Their platform streamlines application processes, reporting, and impact measurement, helping nonprofits efficiently allocate resources and demonstrate outcomes. Request a demo to explore their comprehensive suite for grantmakers and charitable institutions.
image: https://www.foundant.com/wp-content/uploads/2026/04/Foundant-OG-Image.jpg
layout: provider
modified: '2026-12-16'
name: Foundant
nav: Providers
network: true
overview: 'Foundant is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Software, Grant Management, Nonprofit Tech, Foundations, and Social Good.


  Foundant''s developer surface includes support, pricing, engineering blog, documentation, and 15 more developer resources.'
random_paper: 23
score:
  band: emerging
  composite: 24.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.97
      facet: regulatory
      mean: 15.1
      score: 28.2
      weight: 0.15
    base: 22.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.92
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 57.1
    operational_transparency: 28.6
  previous_composite: 24.9
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Foundant Domain Security
  slug: foundant-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Foundant Trust Center
  slug: foundant-trust-center
  summary_line: SOC 2, GDPR
slug: foundant
tags:
- Software
- Grant Management
- Nonprofit Tech
- Foundations
- Social Good
website: https://www.foundant.com
---
