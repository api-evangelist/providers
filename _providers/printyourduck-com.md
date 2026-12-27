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
- description: Manual quote intake API for custom 3D printing. Payment is never collected at upload.
  name: PrintYourDuck Quote Request API
  slug: printyourduck-quote-request-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/printyourduck-com/security/printyourduck-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/printyourduck-com-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/printyourduck-com/conformance/printyourduck-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/printyourduck-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/printyourduck-com/llms/printyourduck-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/printyourduck-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/printyourduck-com/well-known/printyourduck-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/printyourduck-com-security.txt
- group: agent
  href: https://artifacts.apis.io/printyourduck-com/well-known/printyourduck-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/printyourduck-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/printyourduck-com/hosts/printyourduck-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/printyourduck-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/printyourduck-com/vendors/printyourduck-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/printyourduck-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://printyourduck.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://printyourduck.com/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://printyourduck.com/guides/is-my-3d-model-printable
- group: docs
  title: ''
  type: APIReference
  url: https://printyourduck.com/llms.txt
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/printyourduck
- group: auth
  href: https://artifacts.apis.io/printyourduck-com/security/printyourduck-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/printyourduck-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/printyourduck-com/security/printyourduck-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/printyourduck-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://printyourduck.com/
created: '2026-11-21'
description: PrintYourDuck offers affordable custom 3D printing services, turning digital models into physical parts, prototypes, household items, props, and unique creations. Users can upload STL, STEP, 3MF, OBJ, or ZIP files for manual quotes before payment, catering to hobbyists, designers, and small businesses.
image: https://printyourduck.com/opengraph-image?6ab967b170255a41
layout: provider
modified: '2026-11-21'
name: PrintYourDuck
nav: Providers
network: true
overview: 'PrintYourDuck is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, 3D Printing, Custom Manufacturing, Prototyping, and Hobbyist.


  PrintYourDuck''s developer surface includes documentation, API reference, and 13 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 19.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 15.1
      score: 26.5
      weight: 0.15
    base: 17.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.16
  coverage:
    artifact_dirs: 11
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 83.9
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.2
  provenance:
    conformance: derived
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: PrintYourDuck Domain Security
  slug: printyourduck-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: PrintYourDuck Vulnerability Disclosure
  slug: printyourduck-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: printyourduck-com
tags:
- Company
- 3D Printing
- Custom Manufacturing
- Prototyping
- Hobbyist
website: https://printyourduck.com/
---
