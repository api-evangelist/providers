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
    error_semantics: derived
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
  score: 28.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Certificate Transparency search: certificates by domain, organization, serial, fingerprint, public key or CA, and the hostnames under a domain. Requests work without a key (shared pool, 100 per day); '
  name: ctlogs.dev API
  slug: ctlogsdev-api
- baseURL: https://api.ctlogs.dev
  baseurl_source: declared
  description: 'Certificate Transparency search: certificates by domain, organization, serial, fingerprint, public key or CA, and the hostnames under a domain. Requests work without a key (shared pool, 100 per day); '
  name: ctlogs.dev API API
  slug: ctlogs-dev-api-api
artifact_total: 11
common:
- group: design
  href: https://artifacts.apis.io/ctlogs-dev/rules/ctlogs-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/ctlogs-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/ctlogs-dev/json-ld/ctlogs-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ctlogs-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/ctlogs-dev/vocabulary/ctlogs-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ctlogs-dev-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/ctlogs-dev/data-model/ctlogs-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ctlogs-dev-data-model.yml
- group: design
  href: https://artifacts.apis.io/ctlogs-dev/errors/ctlogs-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ctlogs-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ctlogs-dev/conformance/ctlogs-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ctlogs-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ctlogs-dev/llms/ctlogs-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ctlogs-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/ctlogs-dev/well-known/ctlogs-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ctlogs-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/ctlogs-dev/hosts/ctlogs-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ctlogs-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/ctlogs-dev/vendors/ctlogs-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ctlogs-dev-vendors.yml
- group: build
  href: https://artifacts.apis.io/ctlogs-dev/packages/ctlogs-dev-packages.yml
  title: ''
  type: SDKs
  url: packages/ctlogs-dev-packages.yml
- group: build
  href: https://artifacts.apis.io/ctlogs-dev/packages/ctlogs-dev-packages.yml
  title: ''
  type: Packages
  url: packages/ctlogs-dev-packages.yml
- group: docs
  title: ''
  type: APIReference
  url: https://api.ctlogs.dev/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ctlogs
- group: auth
  href: https://artifacts.apis.io/ctlogs-dev/security/ctlogs-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ctlogs-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ctlogs.dev
- group: docs
  title: ''
  type: Documentation
  url: https://api.ctlogs.dev
- group: company
  title: ''
  type: Blog
  url: https://ctlogs.dev/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ctlogs.dev/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ctlogs.dev/terms
created: '2026-11-22'
description: APPS34 operates ctlogs.dev, a search engine over the public Certificate Transparency record. It continuously ingests every public CT log into a single index, enabling searchable access to billions of TLS certificates by domain, organization, serial number, fingerprint, or public key. The service offers a free JSON API for non‑commercial use and paid plans for higher limits and archival data, with documentation and support provided on its site.
json_schemas:
- name: BimiList
  property_count: 9
  slug: ctlogs-dev-bimi-list
- name: CADetail
  property_count: 17
  slug: ctlogs-dev-cadetail
- name: CertDetail
  property_count: 26
  slug: ctlogs-dev-cert-detail
- name: CertList
  property_count: 9
  slug: ctlogs-dev-cert-list
- name: FirstSeen
  property_count: 7
  slug: ctlogs-dev-first-seen
- name: HostList
  property_count: 5
  slug: ctlogs-dev-host-list
jsonld:
- class_count: 17
  name: Ctlogs Dev Context
  property_count: 100
  slug: ctlogs-dev-context
layout: provider
modified: '2026-11-22'
name: APPS34
nav: Providers
network: true
overview: 'APPS34 publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including ctlogs.dev API API, and 1 more. Tagged areas include Certificate Transparency, Search Engines, JSON, and Open Data.


  The APPS34 catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  APPS34''s developer surface includes API reference, documentation, engineering blog, and 17 more developer resources.'
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: APPS34 API Rules
  rule_count: 59
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 2
  slug: ctlogs-dev-rules
score:
  band: thin
  composite: 33.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.98
      facet: regulatory
      mean: 13.3
      score: 19.8
      weight: 0.15
    base: 32.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.9
  coverage:
    artifact_dirs: 21
    catalog_earned: 55.8
    catalog_earned_first_party: 0.0
    catalog_gap: 59.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 60.3
    developer_ergonomics: 25.6
    discoverability: 60.7
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 33.9
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: APPS34 Domain Security
  slug: ctlogs-dev-domain-security
  summary_line: TLSv1.3 · DMARC
slug: ctlogs-dev
tags:
- Certificate Transparency
- Search Engines
- JSON
- Open Data
website: https://ctlogs.dev
---
