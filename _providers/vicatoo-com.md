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
    well_known_catalog: true
  schema_version: '0.2'
  score: 3.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/vicatoo-com/security/vicatoo-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/vicatoo-com-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/vicatoo-com/llms/vicatoo-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vicatoo-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/vicatoo-com/well-known/vicatoo-com-vicatoo-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/vicatoo-com-vicatoo-security.txt
- group: auth
  href: https://artifacts.apis.io/vicatoo-com/well-known/vicatoo-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/vicatoo-com-security.txt
- group: agent
  href: https://artifacts.apis.io/vicatoo-com/well-known/vicatoo-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vicatoo-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/vicatoo-com/hosts/vicatoo-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vicatoo-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/vicatoo-com/vendors/vicatoo-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/vicatoo-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/vicatoo-com/security/vicatoo-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/vicatoo-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/vicatoo-com/security/vicatoo-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vicatoo-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vicatoo.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.vicatoo.com/guides
- group: start
  title: ''
  type: Login
  url: https://www.vicatoo.com/login
- group: company
  title: ''
  type: Newsroom
  url: https://www.vicatoo.com/press
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.vicatoo.com/privacy-policy
- group: start
  title: ''
  type: SignUp
  url: https://www.vicatoo.com/register
- group: operate
  title: ''
  type: Support
  url: https://www.vicatoo.com/help
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.vicatoo.com/terms-and-conditions
coverage:
  checked: '2026-11-28'
  detail: Documentation pages are reachable but no OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found.
  evidence:
  - status: 200
    url: https://www.vicatoo.com/guides
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-28'
description: Vicatoo is an AI‑enhanced hotel booking platform that simplifies travel planning by offering personalised suggestions, price comparisons, and a seamless reservation experience. Leveraging artificial intelligence, Vicatoo analyses user preferences to recommend hotels and destinations, while integrating multiple payment options and multilingual support. The service aims to make hotel booking faster, more transparent, and tailored to individual traveler needs, catering to both leisure and business customers worldwide.
image: https://www.vicatoo.com/storage/settings/9dol1U1IsLk0sD5wnWvfMne56F6LegtfdegTMCWp.webp
layout: provider
modified: '2026-11-28'
name: Vicatoo
nav: Providers
network: true
overview: 'Vicatoo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Travel, Artificial Intelligence, Hotel Booking, and Software-as-a-Service.


  Vicatoo''s developer surface includes documentation, signup flow, support, and 14 more developer resources.'
random_paper: 1
score:
  band: emerging
  composite: 17.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.78
      facet: regulatory
      mean: 15.1
      score: 20.3
      weight: 0.15
    base: 16.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.15
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 67.9
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Vicatoo Domain Security
  slug: vicatoo-com-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Vicatoo Vulnerability Disclosure
  slug: vicatoo-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: vicatoo-com
tags:
- Company
- Travel
- Artificial Intelligence
- Hotel Booking
- Software-as-a-Service
website: https://vicatoo.com/
---
