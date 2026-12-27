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
    cli: quarter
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
  score: 20.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: GraphQL API for Mason platform
  name: Mason API
  slug: mason-api
- baseURL: https://api.bymason.com
  baseurl_source: declared
  description: Mason API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-15); not the provider's own document.
  name: Mason API
  slug: mason-america-api
artifact_total: 8
common:
- group: design
  href: https://artifacts.apis.io/mason-america/rules/mason-america-rules.yml
  title: ''
  type: Spectral
  url: rules/mason-america-rules.yml
- group: design
  href: https://artifacts.apis.io/mason-america/json-ld/mason-america-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mason-america-context.jsonld
- group: design
  href: https://artifacts.apis.io/mason-america/vocabulary/mason-america-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mason-america-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/mason-america/data-model/mason-america-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mason-america-data-model.yml
- group: build
  href: https://artifacts.apis.io/mason-america/cli/mason-america-cli.yml
  title: ''
  type: CLI
  url: cli/mason-america-cli.yml
- group: operate
  href: https://artifacts.apis.io/mason-america/changelog/mason-america-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/mason-america-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.bymason.com/security
- group: design
  href: https://artifacts.apis.io/mason-america/conformance/mason-america-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mason-america-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mason-america/well-known/mason-america-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mason-america-well-known.yml
- group: other
  href: https://artifacts.apis.io/mason-america/hosts/mason-america-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mason-america-hosts.yml
- group: other
  href: https://artifacts.apis.io/mason-america/vendors/mason-america-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mason-america-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bymason.com/terms-and-conditions
- group: operate
  title: ''
  type: Support
  url: https://support.bymason.com/hc/en-us
- group: operate
  title: ''
  type: StatusPage
  url: https://status.bymason.com/
- group: auth
  title: ''
  type: Security
  url: https://www.bymason.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bymason.com/privacy-policy
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.bymason.com/mason-os/release-notes/os6
- group: company
  title: ''
  type: Blog
  url: https://www.bymason.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.bymason.com/setup-guide
- group: docs
  title: ''
  type: Documentation
  url: https://docs.bymason.com/
- group: auth
  href: https://artifacts.apis.io/mason-america/security/mason-america-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/mason-america-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/mason-america/security/mason-america-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/mason-america-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/mason-america/security/mason-america-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mason-america-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.bymason.com/
created: '2026-12-15'
description: Mason provides an integrated hardware stack for healthcare and enterprise, offering purpose‑built Android devices, rugged smartphones, tablets, and smartwatches with built‑in cellular connectivity and over‑the‑air updates. Since 2015 the company has deployed over 300,000 devices serving more than 100,000 patients across 65+ countries, supporting clinical trials, remote patient monitoring, and enterprise field operations. Mason’s platform includes the Mason Controller for fleet management, secure data handling, and compliance with healthcare regulations.
image: https://cdn.prod.website-files.com/6ae221086d598e4abc44fc5a/6af63964ea94a4c796014a92_Bymason%20Home%20Hero%20Image.webp
json_schemas:
- name: PostV1DefaultDeviceBroadcastRequest
  property_count: 4
  slug: mason-america-post-v1-default-device-broadcast-request
jsonld:
- class_count: 1
  name: Mason America Context
  property_count: 4
  slug: mason-america-context
layout: provider
modified: '2026-12-15'
name: Mason
nav: Providers
network: true
overview: 'Mason is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Medical Technology, Life Sciences, Hospitals, Enterprise, and Hardware.


  The Mason catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Mason''s developer surface includes CLI, changelog, support, engineering blog, getting-started guide, documentation, and 18 more developer resources.'
random_paper: 29
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Mason API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: mason-america-rules
score:
  band: thin
  composite: 35.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.72
      facet: regulatory
      mean: 12.1
      score: 30.2
      weight: 0.15
    base: 32.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.44
  coverage:
    artifact_dirs: 18
    catalog_earned: 53.2
    catalog_earned_first_party: 0.0
    catalog_gap: 61.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 29.8
    contract_governance: 22.0
    contract_quality: 20.5
    developer_ergonomics: 37.2
    discoverability: 66.1
    operational_transparency: 38.1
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
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 30.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Mason Domain Security
  slug: mason-america-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Mason Vulnerability Disclosure
  slug: mason-america-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Mason Trust Center
  slug: mason-america-trust-center
  summary_line: SOC 2
slug: mason-america
tags:
- Medical Technology
- Life Sciences
- Hospitals
- Enterprise
- Hardware
- Device Management
- Connectivity
website: https://www.bymason.com/
---
