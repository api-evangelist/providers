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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 38.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: ThreatCluster threat intelligence API providing feeds and lookup endpoints.
  name: ThreatCluster API
  slug: threatcluster-api
- baseURL: https://threatcluster.io
  baseurl_source: declared
  description: ThreatCluster Public API
  name: ThreatCluster Public API API
  slug: threatcluster-public-api-api
artifact_total: 13
common:
- group: design
  href: https://artifacts.apis.io/threatcluster-io/rules/threatcluster-io-rules.yml
  title: ''
  type: Spectral
  url: rules/threatcluster-io-rules.yml
- group: design
  href: https://artifacts.apis.io/threatcluster-io/json-ld/threatcluster-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/threatcluster-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/threatcluster-io/vocabulary/threatcluster-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/threatcluster-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/threatcluster-io/conformance/threatcluster-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/threatcluster-io-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/threatcluster-io/plans/threatcluster-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/threatcluster-io-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/threatcluster-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/threatcluster-io/data-model/threatcluster-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/threatcluster-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/threatcluster-io/cli/threatcluster-io-cli.yml
  title: ''
  type: CLI
  url: cli/threatcluster-io-cli.yml
- group: auth
  href: https://artifacts.apis.io/threatcluster-io/security/threatcluster-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/threatcluster-io-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/threatcluster-io/errors/threatcluster-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/threatcluster-io-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/threatcluster-io/llms/threatcluster-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/threatcluster-io-llms.txt
- group: auth
  href: https://artifacts.apis.io/threatcluster-io/well-known/threatcluster-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/threatcluster-io-security.txt
- group: agent
  href: https://artifacts.apis.io/threatcluster-io/well-known/threatcluster-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/threatcluster-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/threatcluster-io/hosts/threatcluster-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/threatcluster-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/threatcluster-io/vendors/threatcluster-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/threatcluster-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://threatcluster.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://threatcluster.io/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://threatcluster.io/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://threatcluster.io/press
- group: start
  title: ''
  type: GettingStarted
  url: https://threatcluster.io/get-started
- group: docs
  title: ''
  type: Documentation
  url: https://threatcluster.io/guides
- group: company
  title: ''
  type: Blog
  url: https://blog.threatcluster.io/
- group: docs
  title: ''
  type: APIReference
  url: https://threatcluster.io/about/api-reference
- group: auth
  href: https://artifacts.apis.io/threatcluster-io/security/threatcluster-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/threatcluster-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/threatcluster-io/security/threatcluster-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/threatcluster-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://threatcluster.io/
created: '2026-11-26'
description: ThreatCluster provides a threat intelligence platform offering real-time feeds, API access to over 70 endpoints covering threats, IOCs, dark web data, and vulnerability information. It supports integration via REST, OpenAPI specifications, and CLI tools, enabling security teams to enrich alerts, automate blocklists, and build sector-specific monitoring. The service includes free tier access, paid plans with extended history and write capabilities, and extensive documentation for developers.
image: https://threatcluster.io/images/og-image.png
json_schemas:
- name: CveAlertRuleCreate
  property_count: 20
  slug: threatcluster-io-cve-alert-rule-create
- name: CveAlertRuleUpdate
  property_count: 21
  slug: threatcluster-io-cve-alert-rule-update
- name: CveDetail
  property_count: 23
  slug: threatcluster-io-cve-detail
- name: GroupDetailResponse
  property_count: 20
  slug: threatcluster-io-group-detail-response
- name: ThreatDetailResponse
  property_count: 33
  slug: threatcluster-io-threat-detail-response
- name: VictimEnrichmentResponse
  property_count: 54
  slug: threatcluster-io-victim-enrichment-response
jsonld:
- class_count: 109
  name: Threatcluster Io Context
  property_count: 329
  slug: threatcluster-io-context
layout: provider
modified: '2026-11-26'
name: ThreatCluster
nav: Providers
network: true
overview: 'ThreatCluster publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Public API API, and 1 more. Tagged areas include Threat Intelligence, Security, Data Feed, and Cybersecurity.


  The ThreatCluster catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ThreatCluster''s developer surface includes CLI, pricing, getting-started guide, documentation, engineering blog, API reference, and 20 more developer resources.'
plans:
- name: ThreatCluster Plans Pricing
  plan_count: 4
  slug: threatcluster-io-plans-pricing
random_paper: 39
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: ThreatCluster API Rules
  rule_count: 52
  severity_counts:
    error: 44
    hint: 0
    info: 2
    warn: 6
  slug: threatcluster-io-rules
score:
  band: developing
  composite: 47.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.84
  coverage:
    artifact_dirs: 22
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 60.3
    developer_ergonomics: 45.8
    discoverability: 76.8
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 47.8
  provenance:
    conformance: derived
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: ThreatCluster Domain Security
  slug: threatcluster-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: ThreatCluster Vulnerability Disclosure
  slug: threatcluster-io-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: threatcluster-io
tags:
- Threat Intelligence
- Security
- Data Feed
- Cybersecurity
website: https://threatcluster.io/
---
