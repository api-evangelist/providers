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
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/staah/security/staah-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/staah-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/staah/conformance/staah-conformance.yml
  title: ''
  type: Conformance
  url: conformance/staah-conformance.yml
- group: agent
  href: https://artifacts.apis.io/staah/llms/staah-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/staah-llms.txt
- group: auth
  href: https://artifacts.apis.io/staah/well-known/staah-help-staah-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/staah-help-staah-security.txt
- group: agent
  href: https://artifacts.apis.io/staah/well-known/staah-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/staah-well-known.yml
- group: other
  href: https://artifacts.apis.io/staah/hosts/staah-hosts.yml
  title: ''
  type: Hosts
  url: hosts/staah-hosts.yml
- group: other
  href: https://artifacts.apis.io/staah/vendors/staah-vendors.yml
  title: ''
  type: Vendors
  url: vendors/staah-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.staah.com/terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.staah.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.staah.com/news/
- group: start
  title: ''
  type: Login
  url: https://www.staah.com/login/
- group: other
  title: ''
  type: Leadership
  url: https://www.staah.com/category/blogs/management/
- group: auth
  href: https://artifacts.apis.io/staah/security/staah-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/staah-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/staah/security/staah-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/staah-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.staah.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.staah.com/resources/
- group: operate
  title: ''
  type: Support
  url: https://help-staah.theaccessgroup.com/en/
- group: company
  title: ''
  type: Blog
  url: https://www.staah.com/blogs/
coverage:
  checked: '2026-11-17'
  detail: The provider's documentation pages return HTTP 403, preventing access to machine‑readable specifications.
  evidence:
  - status: 403
    url: https://www.staah.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-16'
description: STAAH provides cloud‑based hotel channel management, revenue management, booking engine, reputation management and voucher solutions. Their platform connects hospitality providers to over 2,000 distribution channels, global distribution systems and payment gateways, helping hotels increase direct bookings, optimize pricing and streamline operations across independent properties and hotel groups.
image: https://www.staah.com/wp-content/uploads/2023/11/staah.png
layout: provider
modified: '2026-11-16'
name: STAAH
nav: Providers
network: true
overview: 'STAAH is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Hospitality, Software-as-a-Service, Channel Management, and Revenue Management.


  STAAH''s developer surface includes documentation, support, engineering blog, and 15 more developer resources.'
random_paper: 9
score:
  band: emerging
  composite: 21.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    base: 19.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.55
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 69.6
    operational_transparency: 9.5
  previous_composite: 21.5
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: STAAH Domain Security
  slug: staah-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: STAAH Vulnerability Disclosure
  slug: staah-vulnerability-disclosure
  summary_line: no policy recorded
slug: staah
tags:
- Company
- Hospitality
- Software-as-a-Service
- Channel Management
- Revenue Management
website: https://www.staah.com/
---
