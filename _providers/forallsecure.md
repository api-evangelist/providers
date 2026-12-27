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
    well_known_catalog: false
  schema_version: '0.2'
  score: 12.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API reference for Mayhem Security's testing platform as documented.
  name: Mayhem API
  slug: mayhem-api
- description: ForAllSecure API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-02); not the provider's own document.
  name: ForAllSecure API
  slug: forallsecure-api
artifact_total: 4
common:
- group: design
  href: https://artifacts.apis.io/forallsecure/rules/forallsecure-rules.yml
  title: ''
  type: Spectral
  url: rules/forallsecure-rules.yml
- group: design
  href: https://artifacts.apis.io/forallsecure/vocabulary/forallsecure-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/forallsecure-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/forallsecure/conformance/forallsecure-conformance.yml
  title: ''
  type: Conformance
  url: conformance/forallsecure-conformance.yml
- group: auth
  href: https://artifacts.apis.io/forallsecure/well-known/forallsecure-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/forallsecure-app-security.txt
- group: agent
  href: https://artifacts.apis.io/forallsecure/well-known/forallsecure-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/forallsecure-well-known.yml
- group: other
  href: https://artifacts.apis.io/forallsecure/hosts/forallsecure-hosts.yml
  title: ''
  type: Hosts
  url: hosts/forallsecure-hosts.yml
- group: other
  href: https://artifacts.apis.io/forallsecure/vendors/forallsecure-vendors.yml
  title: ''
  type: Vendors
  url: vendors/forallsecure-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mayhem.security/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mayhem.security/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://mayhem.security/press
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/forallsecure
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.mayhem.security/dynamic-sbom/guides/quickstart/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.mayhem.security/release-notes/current-version/
- group: company
  title: ''
  type: Blog
  url: https://mayhem.security/blog/nga
- group: docs
  title: ''
  type: APIReference
  url: https://docs.mayhem.security/code-testing/reference/mayhemfile/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.mayhem.security/
- group: auth
  href: https://artifacts.apis.io/forallsecure/security/forallsecure-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/forallsecure-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mayhem.security
coverage:
  checked: '2026-12-02'
  detail: Provider documentation is publicly available but no machine‑readable OpenAPI/AsyncAPI/GraphQL spec could be found.
  evidence:
  - status: 200
    url: https://docs.mayhem.security/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-01'
description: ForAllSecure, operating under the Mayhem Security brand, provides AI‑powered API, code, and SBOM security testing platforms. Their solutions continuously verify APIs, detect vulnerabilities, and reduce false positives, serving enterprises across aerospace, automotive, federal, and medical sectors. The company combines automated penetration testing with dynamic software‑bill‑of‑materials analysis to help customers secure their attack surface and meet compliance requirements.
image: https://cdn.prod.website-files.com/640f25bd69d9b59a5b153b04/6908ebb47cf2e82c3263ee72_Mayhem-OG-Image.png
layout: provider
modified: '2026-12-01'
name: ForAllSecure
nav: Providers
network: true
overview: 'ForAllSecure is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Security, API Testing, Artificial Intelligence, Automation, and Enterprise.


  The ForAllSecure catalog on APIs.io includes 1 Spectral governance ruleset.


  ForAllSecure''s developer surface includes getting-started guide, changelog, engineering blog, API reference, documentation, and 13 more developer resources.'
random_paper: 7
rules:
- authorship: generated
  effective_rule_count: 61
  extends:
  - spectral:oas
  name: ForAllSecure API Rules
  rule_count: 20
  severity_counts:
    error: 18
    hint: 0
    info: 1
    warn: 1
  slug: forallsecure-rules
score:
  band: emerging
  composite: 24.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 24.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.71
  coverage:
    artifact_dirs: 15
    catalog_earned: 37.8
    catalog_earned_first_party: 0.0
    catalog_gap: 77.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 10.7
    developer_ergonomics: 30.2
    discoverability: 58.9
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.7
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
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/forallsecure/forallsecure-2026-12-08T210410.png
security:
- kind: domain-security
  name: ForAllSecure Domain Security
  slug: forallsecure-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: forallsecure
tags:
- Security
- API Testing
- Artificial Intelligence
- Automation
- Enterprise
website: https://mayhem.security
---
