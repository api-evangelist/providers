---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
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
    auth_clarity: bearer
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 15.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Persoon.ai Inc. API as documented publicly: 1 operations. Contract generated from the documentation by API Evangelist (2026-11-24); not the provider''s own document.'
  name: Persoon.ai Inc. API
  slug: shipreadymetrics-com-api
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/shipreadymetrics-com/plans/shipreadymetrics-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/shipreadymetrics-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/shipreadymetrics-com/rules/shipreadymetrics-com-rules.yml
  title: ''
  type: Spectral
  url: rules/shipreadymetrics-com-rules.yml
- group: design
  href: https://artifacts.apis.io/shipreadymetrics-com/vocabulary/shipreadymetrics-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/shipreadymetrics-com-vocabulary.yml
- group: auth
  title: ''
  type: Security
  url: https://shipreadymetrics.com/legal/vulnerability-disclosure-policy
- group: auth
  href: https://artifacts.apis.io/shipreadymetrics-com/authentication/shipreadymetrics-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/shipreadymetrics-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/shipreadymetrics-com/conformance/shipreadymetrics-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/shipreadymetrics-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/shipreadymetrics-com/llms/shipreadymetrics-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/shipreadymetrics-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/shipreadymetrics-com/well-known/shipreadymetrics-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/shipreadymetrics-com-security.txt
- group: auth
  href: https://artifacts.apis.io/shipreadymetrics-com/well-known/shipreadymetrics-com-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/shipreadymetrics-com-app-security.txt
- group: agent
  href: https://artifacts.apis.io/shipreadymetrics-com/well-known/shipreadymetrics-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/shipreadymetrics-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/shipreadymetrics-com/hosts/shipreadymetrics-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/shipreadymetrics-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/shipreadymetrics-com/vendors/shipreadymetrics-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/shipreadymetrics-com-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://shipreadymetrics.com/trust
- group: operate
  title: ''
  type: StatusPage
  url: https://shipreadymetrics.com/status
- group: company
  title: ''
  type: Newsroom
  url: https://shipreadymetrics.com/press
- group: start
  title: ''
  type: Login
  url: https://shipreadymetrics.com/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://shipreadymetrics.com/developers
- group: operate
  title: ''
  type: ChangeLog
  url: https://shipreadymetrics.com/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://shipreadymetrics.com/docs/integrations
- group: auth
  href: https://artifacts.apis.io/shipreadymetrics-com/security/shipreadymetrics-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/shipreadymetrics-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/shipreadymetrics-com/security/shipreadymetrics-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shipreadymetrics-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://shipreadymetrics.com/
- group: docs
  title: ''
  type: Documentation
  url: https://shipreadymetrics.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://shipreadymetrics.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://shipreadymetrics.com/blog
- group: operate
  title: ''
  type: Support
  url: https://shipreadymetrics.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://shipreadymetrics.com/legal/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://shipreadymetrics.com/legal/terms-of-service
coverage:
  checked: '2026-11-24'
  detail: Documentation is provided as HTML pages without any machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL specifications.
  evidence:
  - status: 200
    url: https://shipreadymetrics.com/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-24'
description: Persoon.ai Inc., operating as ShipReady Metrics, provides an executive platform for engineering investment intelligence and AI governance. It helps leaders prioritize technology investments, align them with business strategy, and maximize enterprise value through data-driven risk modeling, compliance readiness, and AI readiness solutions. The platform offers free tools, resources, and detailed documentation for secure, least‑privilege access and transparent data handling.
image: https://shipreadymetrics.com/opengraph-image
layout: provider
modified: '2026-11-24'
name: Persoon.ai Inc.
nav: Providers
network: true
overview: 'Persoon.ai Inc. is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Engineering, Artificial Intelligence, Investment, Governance, and Metrics.


  The Persoon.ai Inc. catalog on APIs.io includes 1 Spectral governance ruleset.


  Persoon.ai Inc.''s developer surface includes authentication, changelog, getting-started guide, documentation, pricing, engineering blog, support, and 21 more developer resources.'
plans:
- name: Persoon.ai Inc. Plans Pricing
  plan_count: 3
  slug: shipreadymetrics-com-plans-pricing
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 66
  extends:
  - spectral:oas
  name: Persoon.ai Inc. API Rules
  rule_count: 25
  severity_counts:
    error: 23
    hint: 0
    info: 1
    warn: 1
  slug: shipreadymetrics-com-rules
score:
  band: developing
  composite: 44.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.85
      facet: regulatory
      mean: 15.1
      score: 34.1
      weight: 0.15
    base: 41.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.5
  coverage:
    artifact_dirs: 17
    catalog_earned: 49.8
    catalog_earned_first_party: 12.0
    catalog_gap: 65.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 22.0
    contract_quality: 12.0
    developer_ergonomics: 48.8
    discoverability: 76.8
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 44.5
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Persoon.ai Inc. Authentication
  slug: shipreadymetrics-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Persoon.ai Inc. Domain Security
  slug: shipreadymetrics-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Persoon.ai Inc. Vulnerability Disclosure
  slug: shipreadymetrics-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: shipreadymetrics-com
tags:
- Engineering
- Artificial Intelligence
- Investment
- Governance
- Metrics
website: https://shipreadymetrics.com/
---
