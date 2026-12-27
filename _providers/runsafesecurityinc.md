---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    operation_distinctiveness: distinct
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
  score: 16.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API documentation for RunSafe Security's platform, covering SBOM generation, license compliance, vulnerability identification, and runtime protection.
  name: RunSafe Security API
  slug: runsafe-security-api
- baseURL: https://packages.runsafesecurity.com
  baseurl_source: declared
  description: RunSafe Security API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-24); not the provider's own document.
  name: RunSafe Security API
  slug: runsafesecurityinc-api
artifact_total: 5
common:
- group: design
  href: https://artifacts.apis.io/runsafesecurityinc/rules/runsafesecurityinc-rules.yml
  title: ''
  type: Spectral
  url: rules/runsafesecurityinc-rules.yml
- group: design
  href: https://artifacts.apis.io/runsafesecurityinc/vocabulary/runsafesecurityinc-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/runsafesecurityinc-vocabulary.yml
- group: auth
  href: https://artifacts.apis.io/runsafesecurityinc/authentication/runsafesecurityinc-authentication.yml
  title: ''
  type: Authentication
  url: authentication/runsafesecurityinc-authentication.yml
- group: design
  href: https://artifacts.apis.io/runsafesecurityinc/conformance/runsafesecurityinc-conformance.yml
  title: ''
  type: Conformance
  url: conformance/runsafesecurityinc-conformance.yml
- group: other
  href: https://artifacts.apis.io/runsafesecurityinc/hosts/runsafesecurityinc-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/runsafesecurityinc-hosts.yml
- group: other
  href: https://artifacts.apis.io/runsafesecurityinc/vendors/runsafesecurityinc-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/runsafesecurityinc-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://runsafesecurity.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://runsafesecurity.com/privacy-policy/
- group: start
  title: ''
  type: Login
  url: https://app.runsafesecurity.com/sign-in
- group: company
  title: ''
  type: Blog
  url: https://runsafesecurity.com/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.runsafesecurity.com/identify/2.10.0/linux-cpp-sbom-quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://docs.runsafesecurity.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/runsafesecurity
- group: auth
  href: https://artifacts.apis.io/runsafesecurityinc/security/runsafesecurityinc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/runsafesecurityinc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://runsafesecurity.com
coverage:
  checked: '2026-12-24'
  detail: Documentation is publicly available but no machine‑readable OpenAPI, GraphQL, AsyncAPI, gRPC or WSDL contracts were found.
  evidence:
  - status: 200
    url: https://docs.runsafesecurity.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-20'
description: RunSafe Security provides embedded software cybersecurity solutions, offering SBOM generation, license compliance, vulnerability identification, runtime protection, and operational software assurance for industries such as automotive, medical devices, aerospace, industrial automation, high‑tech manufacturing, energy, and railway. Their platform helps organizations meet regulatory requirements like CRA and FDA, protect critical embedded systems, and ensure software supply‑chain security throughout the product lifecycle.
image: https://runsafesecurity.com/wp-content/uploads/2024/09/RunSafe_Homepage_FeaturedImage.png
layout: provider
modified: '2026-12-20'
name: RunSafe Security
nav: Providers
network: true
overview: 'RunSafe Security is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Embedded, SBOM, and Compliance.


  The RunSafe Security catalog on APIs.io includes 1 Spectral governance ruleset.


  RunSafe Security''s developer surface includes authentication, engineering blog, getting-started guide, documentation, and 11 more developer resources.'
random_paper: 38
rules:
- authorship: generated
  effective_rule_count: 70
  extends:
  - spectral:oas
  name: RunSafe Security API Rules
  rule_count: 29
  severity_counts:
    error: 27
    hint: 0
    info: 1
    warn: 1
  slug: runsafesecurityinc-rules
score:
  band: emerging
  composite: 25.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 24.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.41
  coverage:
    artifact_dirs: 14
    catalog_earned: 37.8
    catalog_earned_first_party: 0.0
    catalog_gap: 77.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 13.5
    developer_ergonomics: 34.9
    discoverability: 57.1
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: RunSafe Security Authentication
  slug: runsafesecurityinc-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: RunSafe Security Domain Security
  slug: runsafesecurityinc-domain-security
  summary_line: TLSv1.3 · DMARC
slug: runsafesecurityinc
tags:
- Company
- Security
- Embedded
- SBOM
- Compliance
website: https://runsafesecurity.com
---
