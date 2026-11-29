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
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: verified
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 39.7
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Citeerbaar Agentic Access
  operation_count: 14
  slug: citeerbaar-nl-agentic-access
  summary_line: 14 operations · 2 acting
api_count: 1
apis:
- baseURL: https://www.citeerbaar.nl/
  baseurl_source: declared
  description: JSON-RPC-endpoints voor MCP-clients en A2A-agents.
  name: Citeerbaar Agents API
  slug: citeerbaar-nl-agents-api
- baseURL: https://www.citeerbaar.nl/
  baseurl_source: declared
  conformant_ops: 9
  description: Alleen-lezen JSON, CC BY 4.0, bronvermelding naar source_page.
  name: Citeerbaar Open data API
  slug: citeerbaar-nl-open-data-api
- baseURL: https://www.citeerbaar.nl/
  baseurl_source: declared
  conformant_ops: 2
  description: Statuscontrole en deze beschrijving.
  name: Citeerbaar Status API
  slug: citeerbaar-nl-status-api
artifact_total: 12
common:
- group: agent
  href: https://artifacts.apis.io/citeerbaar-nl/agentic-access/citeerbaar-nl-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/citeerbaar-nl-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/citeerbaar-nl/rules/citeerbaar-nl-rules.yml
  title: ''
  type: Spectral
  url: rules/citeerbaar-nl-rules.yml
- group: design
  href: https://artifacts.apis.io/citeerbaar-nl/json-ld/citeerbaar-nl-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/citeerbaar-nl-context.jsonld
- group: design
  href: https://artifacts.apis.io/citeerbaar-nl/vocabulary/citeerbaar-nl-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/citeerbaar-nl-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/citeerbaar-nl/data-model/citeerbaar-nl-data-model.yml
  title: ''
  type: DataModel
  url: data-model/citeerbaar-nl-data-model.yml
- group: auth
  href: https://artifacts.apis.io/citeerbaar-nl/security/citeerbaar-nl-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/citeerbaar-nl-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/citeerbaar-nl/errors/citeerbaar-nl-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/citeerbaar-nl-problem-types.yml
- group: design
  href: https://artifacts.apis.io/citeerbaar-nl/conformance/citeerbaar-nl-conformance.yml
  title: ''
  type: Conformance
  url: conformance/citeerbaar-nl-conformance.yml
- group: agent
  href: https://artifacts.apis.io/citeerbaar-nl/llms/citeerbaar-nl-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/citeerbaar-nl-llms.txt
- group: other
  href: https://artifacts.apis.io/citeerbaar-nl/a2a/citeerbaar-nl-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/citeerbaar-nl-a2a.yml
- group: auth
  href: https://artifacts.apis.io/citeerbaar-nl/well-known/citeerbaar-nl-wildbos-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/citeerbaar-nl-wildbos-security.txt
- group: auth
  href: https://artifacts.apis.io/citeerbaar-nl/well-known/citeerbaar-nl-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/citeerbaar-nl-security.txt
- group: auth
  href: https://artifacts.apis.io/citeerbaar-nl/well-known/citeerbaar-nl-estrelle-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/citeerbaar-nl-estrelle-security.txt
- group: auth
  href: https://artifacts.apis.io/citeerbaar-nl/well-known/citeerbaar-nl-citeerbaar-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/citeerbaar-nl-citeerbaar-security.txt
- group: agent
  href: https://artifacts.apis.io/citeerbaar-nl/well-known/citeerbaar-nl-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/citeerbaar-nl-well-known.yml
- group: other
  href: https://artifacts.apis.io/citeerbaar-nl/hosts/citeerbaar-nl-hosts.yml
  title: ''
  type: Hosts
  url: hosts/citeerbaar-nl-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.citeerbaar.nl/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.citeerbaar.nl/api/pricing.json
- group: company
  title: ''
  type: Blog
  url: https://www.citeerbaar.nl/blog/
- group: docs
  title: ''
  type: APIReference
  url: https://www.citeerbaar.nl/docs/
- group: auth
  href: https://artifacts.apis.io/citeerbaar-nl/security/citeerbaar-nl-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/citeerbaar-nl-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/citeerbaar-nl/security/citeerbaar-nl-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/citeerbaar-nl-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.citeerbaar.nl/
- group: other
  href: https://artifacts.apis.io/citeerbaar-nl/privacy/citeerbaar-nl-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/citeerbaar-nl-privacy-policy.yml
created: '2026-11-03'
description: Citeerbaar maakt bedrijven vindbaar en citeerbaar in AI‑systemen zoals ChatGPT, Claude, Copilot, Gemini en Google AI. Ze bieden technische SEO, content en digitale PR om bedrijven te laten verschijnen in AI‑overzichten en zoekresultaten, met een focus op de Nederlandse markt.
image: https://www.citeerbaar.nl/wp-content/themes/citeerbaar/assets/img/og/home.png?v=1778564891
json_schemas:
- name: Envelope
  property_count: 11
  slug: citeerbaar-nl-envelope
- name: EnvelopeZonderHash
  property_count: 10
  slug: citeerbaar-nl-envelope-zonder-hash
- name: FactsMeta
  property_count: 12
  slug: citeerbaar-nl-facts-meta
- name: JsonRpcResponse
  property_count: 4
  slug: citeerbaar-nl-json-rpc-response
jsonld:
- class_count: 5
  name: Citeerbaar Nl Context
  property_count: 34
  slug: citeerbaar-nl-context
layout: provider
modified: '2026-11-03'
name: Citeerbaar
nav: Providers
network: true
overview: 'Citeerbaar publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Agents API, Open data API, and Status API. Tagged areas include Artificial Intelligence, SEO, Digital-PR, Netherlands, and Citations.


  The Citeerbaar catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Citeerbaar''s developer surface includes pricing, engineering blog, API reference, and 21 more developer resources.'
random_paper: 5
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Citeerbaar API Rules
  rule_count: 58
  severity_counts:
    error: 52
    hint: 0
    info: 3
    warn: 3
  slug: citeerbaar-nl-rules
score:
  band: thin
  composite: 36.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.6
      facet: regulatory
      mean: 15.1
      score: 19.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.02
  coverage:
    artifact_dirs: 23
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 22.0
    contract_quality: 70.8
    developer_ergonomics: 9.5
    discoverability: 83.9
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - netherlands
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - benelux
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 36.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.1
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Citeerbaar Domain Security
  slug: citeerbaar-nl-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Citeerbaar Vulnerability Disclosure
  slug: citeerbaar-nl-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: citeerbaar-nl
tags:
- Artificial Intelligence
- SEO
- Digital-PR
- Netherlands
- Citations
website: https://www.citeerbaar.nl/
---
