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
api_count: 1
apis:
- description: 'Kopia API as documented publicly: 1 operations. Contract generated from the documentation by API Evangelist (2026-10-28); not the provider''s own document.'
  name: Kopia API
  slug: kopia-api
artifact_total: 3
common:
- group: design
  href: https://artifacts.apis.io/kopia/rules/kopia-rules.yml
  title: ''
  type: Spectral
  url: rules/kopia-rules.yml
- group: design
  href: https://artifacts.apis.io/kopia/vocabulary/kopia-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/kopia-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/kopia/conformance/kopia-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kopia-conformance.yml
- group: other
  href: https://artifacts.apis.io/kopia/hosts/kopia-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kopia-hosts.yml
- group: other
  href: https://artifacts.apis.io/kopia/vendors/kopia-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kopia-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kopia.io/docs/privacy-policy/
- group: docs
  title: ''
  type: Documentation
  url: https://kopia.io/docs/
- group: operate
  title: ''
  type: ChangeLog
  url: https://kopia.io/docs/release-notes/
- group: docs
  title: ''
  type: APIReference
  url: https://kopia.io/docs/reference/
- group: start
  title: ''
  type: GettingStarted
  url: https://kopia.io/docs/getting-started
- group: auth
  href: https://artifacts.apis.io/kopia/security/kopia-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kopia-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kopia.io/
- group: other
  href: https://artifacts.apis.io/kopia/privacy/kopia-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/kopia-privacy-policy.yml
coverage:
  checked: '2026-10-28'
  detail: The provider's documentation site lists reference pages but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts are publicly available.
  evidence:
  - status: 200
    url: https://kopia.io/docs/reference/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-28'
description: Kopia provides fast, secure, open-source backup software for Windows, macOS, and Linux. It offers encrypted, compressed, and deduplicated backups using cloud storage of your choice, with both GUI and CLI tools. The solution supports scalable architecture for laptops to servers, and includes policies, snapshots, and easy restoration.
image: https://kopia.io/featured-background.jpg
layout: provider
modified: '2026-10-28'
name: Kopia
nav: Providers
network: true
overview: 'Kopia is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Backup, Open Source, Cloud, Security, and Cross-Platform.


  The Kopia catalog on APIs.io includes 1 Spectral governance ruleset.


  Kopia''s developer surface includes documentation, changelog, API reference, getting-started guide, and 9 more developer resources.'
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: Kopia API Rules
  rule_count: 10
  severity_counts:
    error: 8
    hint: 0
    info: 1
    warn: 1
  slug: kopia-rules
score:
  band: emerging
  composite: 20.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 15.1
      score: 11.7
      weight: 0.15
    base: 21.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.81
  coverage:
    artifact_dirs: 14
    catalog_earned: 37.8
    catalog_earned_first_party: 0.0
    catalog_gap: 77.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 22.0
    contract_quality: 11.9
    developer_ergonomics: 27.9
    discoverability: 57.1
    operational_transparency: 14.3
  previous_composite: 20.8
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
    score: 11.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kopia/kopia-2026-11-03T134529.png
security:
- kind: domain-security
  name: Kopia Domain Security
  slug: kopia-domain-security
  summary_line: TLSv1.3 · HSTS
slug: kopia
tags:
- Backup
- Open Source
- Cloud
- Security
- Cross-Platform
website: https://kopia.io/
---
