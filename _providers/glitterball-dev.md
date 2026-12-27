---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
api_count: 1
apis:
- description: Interactive API for Glitterball platform
  name: Glitterball API
  slug: glitterball-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/glitterball-dev/plans/glitterball-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/glitterball-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/glitterball-dev/conformance/glitterball-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/glitterball-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/glitterball-dev/llms/glitterball-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/glitterball-dev-llms.txt
- group: auth
  href: https://artifacts.apis.io/glitterball-dev/well-known/glitterball-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/glitterball-dev-security.txt
- group: auth
  href: https://artifacts.apis.io/glitterball-dev/well-known/glitterball-dev-glitterball-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/glitterball-dev-glitterball-security.txt
- group: agent
  href: https://artifacts.apis.io/glitterball-dev/well-known/glitterball-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/glitterball-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/glitterball-dev/hosts/glitterball-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/glitterball-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/glitterball-dev/vendors/glitterball-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/glitterball-dev-vendors.yml
- group: build
  href: https://artifacts.apis.io/glitterball-dev/packages/glitterball-dev-packages.yml
  title: ''
  type: SDKs
  url: packages/glitterball-dev-packages.yml
- group: build
  href: https://artifacts.apis.io/glitterball-dev/packages/glitterball-dev-packages.yml
  title: ''
  type: Packages
  url: packages/glitterball-dev-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.glitterball.dev/terms
- group: auth
  title: ''
  type: Security
  url: https://www.glitterball.dev/help/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.glitterball.dev/privacy
- group: auth
  href: https://artifacts.apis.io/glitterball-dev/security/glitterball-dev-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/glitterball-dev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/glitterball-dev/security/glitterball-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/glitterball-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://glitterball.dev/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.glitterball.dev/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://www.glitterball.dev/help
- group: operate
  title: ''
  type: Support
  url: https://www.glitterball.dev/help
- group: build
  title: ''
  type: Integrations
  url: https://www.glitterball.dev/integrations/
coverage:
  checked: '2026-11-10'
  detail: Provider documentation pages exist but no machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL contracts were found.
  evidence:
  - status: 200
    url: https://www.glitterball.dev/help
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-10'
description: Glitterball provides an interactive platform that overlays video walkthroughs onto real prototypes, enabling teams to request and gather feedback efficiently. It helps designers and developers showcase their prototypes with guided tours, collect insights, and iterate quickly, improving user experience and product quality.
image: https://www.glitterball.dev/og.png
layout: provider
modified: '2026-11-10'
name: Glitterball
nav: Providers
network: true
overview: 'Glitterball is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Interactive, Prototypes, Feedback, and Video.


  Glitterball''s developer surface includes pricing, documentation, support, and 17 more developer resources.'
plans:
- name: Glitterball Plans Pricing
  plan_count: 2
  slug: glitterball-dev-plans-pricing
random_paper: 18
score:
  band: emerging
  composite: 26.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    base: 23.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.15
  coverage:
    artifact_dirs: 11
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 75.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.2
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
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Glitterball Domain Security
  slug: glitterball-dev-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: Glitterball Vulnerability Disclosure
  slug: glitterball-dev-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: glitterball-dev
tags:
- Company
- Interactive
- Prototypes
- Feedback
- Video
website: https://glitterball.dev/
---
