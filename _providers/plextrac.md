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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 15.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for PlexTrac platform allowing data exchange and integration. Documentation is available in markdown format.
  name: PlexTrac API
  slug: plextrac-api-2
- description: PlexTrac API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-19); not the provider's own document.
  name: PlexTrac API
  slug: plextrac-api
artifact_total: 6
common:
- group: design
  href: https://artifacts.apis.io/plextrac/rules/plextrac-rules.yml
  title: ''
  type: Spectral
  url: rules/plextrac-rules.yml
- group: design
  href: https://artifacts.apis.io/plextrac/vocabulary/plextrac-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/plextrac-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/plextrac/changelog/plextrac-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/plextrac-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.plextrac.com/
- group: auth
  href: https://artifacts.apis.io/plextrac/security/plextrac-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/plextrac-vulnerability-disclosure.yml
- group: operate
  href: https://artifacts.apis.io/plextrac/lifecycle/plextrac-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/plextrac-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/plextrac/lifecycle/plextrac-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/plextrac-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/plextrac/conformance/plextrac-conformance.yml
  title: ''
  type: Conformance
  url: conformance/plextrac-conformance.yml
- group: agent
  href: https://artifacts.apis.io/plextrac/llms/plextrac-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/plextrac-llms.txt
- group: agent
  href: https://artifacts.apis.io/plextrac/well-known/plextrac-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/plextrac-well-known.yml
- group: other
  href: https://artifacts.apis.io/plextrac/hosts/plextrac-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/plextrac-hosts.yml
- group: other
  href: https://artifacts.apis.io/plextrac/vendors/plextrac-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/plextrac-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://plextrac.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://plextrac.com/privacy-policy/
- group: commercial
  title: ''
  type: Pricing
  url: https://plextrac.com/pricing/
- group: company
  title: ''
  type: Newsroom
  url: https://plextrac.com/company/news/
- group: company
  title: ''
  type: Blog
  url: https://plextrac.com/resources/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.plextrac.com/plextrac-documentation/product-documentation-1/account-management/account-admin/security-and-user-management/security/authentication-methods/oauth-openid-setup
- group: docs
  title: ''
  type: Documentation
  url: https://api-docs.plextrac.com/
- group: auth
  href: https://artifacts.apis.io/plextrac/security/plextrac-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/plextrac-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/plextrac/security/plextrac-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/plextrac-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/plextrac/security/plextrac-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/plextrac-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://plextrac.com/
coverage:
  checked: '2026-12-19'
  detail: Documentation provides markdown pages but no OpenAPI/GraphQL/AsyncAPI spec is available.
  evidence:
  - status: 200
    url: https://docs.plextrac.com/plextrac-documentation/api-documentation/overview.md
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-19'
description: PlexTrac provides a Penetration Test Reporting & Management Platform that helps security teams centralize findings, automate reporting, and collaborate across stakeholders. The platform offers customizable dashboards, real‑time status updates, and integrations with popular security tools, enabling efficient vulnerability management and compliance tracking. PlexTrac aims to streamline the entire pen‑test lifecycle from data collection to final client delivery, improving visibility and reducing manual effort for security professionals.
image: https://plextrac.com/wp-content/uploads/2026/03/NewBrand-WebUpdates_CTEM-FullWheel.png
layout: provider
modified: '2026-12-19'
name: PlexTrac
nav: Providers
network: true
overview: 'PlexTrac is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Security, Penetration Testing, Reporting, Platform, and Vulnerability Management.


  The PlexTrac catalog on APIs.io includes 1 Spectral governance ruleset.


  PlexTrac''s developer surface includes changelog, pricing, engineering blog, getting-started guide, documentation, and 18 more developer resources.'
random_paper: 27
rules:
- authorship: generated
  effective_rule_count: 70
  extends:
  - spectral:oas
  name: PlexTrac API Rules
  rule_count: 29
  severity_counts:
    error: 24
    hint: 0
    info: 1
    warn: 4
  slug: plextrac-rules
score:
  band: thin
  composite: 31.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    base: 27.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.22
  coverage:
    artifact_dirs: 15
    catalog_earned: 37.8
    catalog_earned_first_party: 0.0
    catalog_gap: 77.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 22.0
    contract_quality: 9.5
    developer_ergonomics: 23.3
    discoverability: 66.1
    operational_transparency: 31.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 31.2
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: PlexTrac Domain Security
  slug: plextrac-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: PlexTrac Vulnerability Disclosure
  slug: plextrac-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: PlexTrac Trust Center
  slug: plextrac-trust-center
  summary_line: SOC 2, ISO 27001
slug: plextrac
tags:
- Security
- Penetration Testing
- Reporting
- Platform
- Vulnerability Management
website: https://plextrac.com/
---
