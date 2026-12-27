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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 35.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: magento-watch Agentic Access
  operation_count: 22
  slug: magento-watch-agentic-access
  summary_line: 22 operations
api_count: 1
apis:
- description: Free unauthenticated API providing version, patch, security bulletin and health data for Magento Open Source, Adobe Commerce and Mage‑OS.
  name: Magento Lifecycle API
  slug: magento-lifecycle-api
- baseURL: https://magento.watch
  baseurl_source: declared
  conformant_ops: 1
  description: Service metadata
  name: magento-watch Meta API
  slug: magento-watch-meta-api
- baseURL: https://magento.watch
  baseurl_source: declared
  conformant_ops: 2
  description: Adobe Quality Patches Tool patches with resolved applicability
  name: magento-watch Patches API
  slug: magento-watch-patches-api
- baseURL: https://magento.watch
  baseurl_source: declared
  conformant_ops: 2
  description: Security bulletin lookups
  name: magento-watch Security API
  slug: magento-watch-security-api
- baseURL: https://magento.watch
  baseurl_source: declared
  conformant_ops: 2
  description: Community fixes merged upstream, not yet in a release line; not Adobe Quality Patches
  name: magento-watch Upstream Fixes API
  slug: magento-watch-upstream-fixes-api
- baseURL: https://magento.watch
  baseurl_source: declared
  description: Version lifecycle lookups
  name: magento-watch Versions API
  slug: magento-watch-versions-api
artifact_total: 11
common:
- group: other
  href: https://artifacts.apis.io/magento-watch/capabilities/magento-watch-capability-edges.yml
  title: magento-watch Business Capability Map
  type: CapabilityMap
  url: capabilities/magento-watch-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/magento-watch/agentic-access/magento-watch-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/magento-watch-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/magento-watch/rules/magento-watch-rules.yml
  title: ''
  type: Spectral
  url: rules/magento-watch-rules.yml
- group: design
  href: https://artifacts.apis.io/magento-watch/json-ld/magento-watch-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/magento-watch-context.jsonld
- group: design
  href: https://artifacts.apis.io/magento-watch/vocabulary/magento-watch-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/magento-watch-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/magento-watch/data-model/magento-watch-data-model.yml
  title: ''
  type: DataModel
  url: data-model/magento-watch-data-model.yml
- group: design
  href: https://artifacts.apis.io/magento-watch/errors/magento-watch-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/magento-watch-problem-types.yml
- group: design
  href: https://artifacts.apis.io/magento-watch/conformance/magento-watch-conformance.yml
  title: ''
  type: Conformance
  url: conformance/magento-watch-conformance.yml
- group: agent
  href: https://artifacts.apis.io/magento-watch/llms/magento-watch-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/magento-watch-llms.txt
- group: auth
  href: https://artifacts.apis.io/magento-watch/well-known/magento-watch-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/magento-watch-security.txt
- group: agent
  href: https://artifacts.apis.io/magento-watch/well-known/magento-watch-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/magento-watch-well-known.yml
- group: other
  href: https://artifacts.apis.io/magento-watch/hosts/magento-watch-hosts.yml
  title: ''
  type: Hosts
  url: hosts/magento-watch-hosts.yml
- group: other
  href: https://artifacts.apis.io/magento-watch/vendors/magento-watch-vendors.yml
  title: ''
  type: Vendors
  url: vendors/magento-watch-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://magento.watch/security
- group: operate
  title: ''
  type: ChangeLog
  url: https://magento.watch/changelog
- group: auth
  href: https://artifacts.apis.io/magento-watch/security/magento-watch-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/magento-watch-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/magento-watch/security/magento-watch-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/magento-watch-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://magento.watch/
created: '2026-10-30'
description: magento-watch provides a free JSON API and MCP server that tracks Magento Open Source, Adobe Commerce, and Mage‑OS lifecycle information. It offers endpoints for versions, patches, security bulletins, and health checks without authentication, enabling engineers, DevOps, and business analysts to integrate Magento lifecycle data into tools and workflows. The service includes a web UI with documentation, a changelog, and links to related resources.
image: https://magento.watch/og-image.png
jsonld:
- class_count: 49
  name: Magento Watch Context
  property_count: 140
  slug: magento-watch-context
layout: provider
modified: '2026-10-30'
name: magento-watch
nav: Providers
network: true
overview: 'magento-watch publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Meta API, Patches API, Security API, and 3 more. Tagged areas include Company, Magento, Lifecycle, and Open Source.


  The magento-watch catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  magento-watch''s developer surface includes changelog and 17 more developer resources.'
random_paper: 7
rules:
- authorship: generated
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: magento-watch API Rules
  rule_count: 13
  severity_counts:
    error: 11
    hint: 0
    info: 1
    warn: 1
  slug: magento-watch-rules
score:
  band: thin
  composite: 29.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.44
      facet: regulatory
      mean: 15.1
      score: 18.0
      weight: 0.15
    base: 28.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.39
  coverage:
    artifact_dirs: 19
    catalog_earned: 48.8
    catalog_earned_first_party: 0.0
    catalog_gap: 51.3
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 62.9
    developer_ergonomics: 0.0
    discoverability: 75.0
    operational_transparency: 23.8
  previous_composite: 29.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/magento-watch/magento-watch-2026-11-03T135217.png
security:
- kind: domain-security
  name: magento-watch Domain Security
  slug: magento-watch-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
- kind: vulnerability-disclosure
  name: magento-watch Vulnerability Disclosure
  slug: magento-watch-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: magento-watch
tags:
- Company
- Magento
- Lifecycle
- Open Source
website: https://magento.watch/
---
