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
    protected_resource_metadata: documented
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 17.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://mcp.logospell.com
  baseurl_source: declared
  description: 'Logospell API as documented publicly: 1 operations. Contract generated from the documentation by API Evangelist (2026-11-17); not the provider''s own document.'
  name: Logospell API
  slug: logospell-com-api
artifact_total: 3
common:
- group: design
  href: https://artifacts.apis.io/logospell-com/rules/logospell-com-rules.yml
  title: ''
  type: Spectral
  url: rules/logospell-com-rules.yml
- group: design
  href: https://artifacts.apis.io/logospell-com/vocabulary/logospell-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/logospell-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/logospell-com/conformance/logospell-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/logospell-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/logospell-com/llms/logospell-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/logospell-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/logospell-com/well-known/logospell-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/logospell-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/logospell-com/hosts/logospell-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/logospell-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/logospell-com/vendors/logospell-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/logospell-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://logospell.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://logospell.com/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://logospell.com/docs
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/logospell
- group: auth
  href: https://artifacts.apis.io/logospell-com/security/logospell-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/logospell-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://logospell.com/
coverage:
  checked: '2026-11-17'
  detail: Documentation is publicly available but provides no OpenAPI, AsyncAPI, GraphQL, or other machine‑readable specification.
  evidence:
  - status: 200
    url: https://logospell.com/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-17'
description: Logospell provides AI-powered image set generation via a Model Context Protocol (MCP) service. Users can create cohesive image sets, character variations, illustrations, concepts, and logo ideas in a single style, with options for transparent backgrounds and extended credits. The platform offers a free tier with three credits, paid credit packs, and integrates with AI agents for automated generation. Documentation, tutorials, and pricing are available on the site.
image: https://logospell.com/og-image-16x9.jpg
layout: provider
modified: '2026-11-17'
name: Logospell
nav: Providers
network: true
overview: 'Logospell is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Image Generation, MCP, Software-as-a-Service, and Creative Tools.


  The Logospell catalog on APIs.io includes 1 Spectral governance ruleset.


  Logospell''s developer surface includes documentation and 12 more developer resources.'
random_paper: 21
rules:
- authorship: generated
  effective_rule_count: 65
  extends:
  - spectral:oas
  name: Logospell API Rules
  rule_count: 24
  severity_counts:
    error: 22
    hint: 0
    info: 1
    warn: 1
  slug: logospell-com-rules
score:
  band: emerging
  composite: 19.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.69
      facet: regulatory
      mean: 17.9
      score: 13.3
      weight: 0.15
    base: 20.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.84
  coverage:
    artifact_dirs: 15
    catalog_earned: 42.8
    catalog_earned_first_party: 0.0
    catalog_gap: 72.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 35.6
    contract_quality: 12.2
    developer_ergonomics: 9.3
    discoverability: 73.2
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.8
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/logospell-com/logospell-com-2026-12-08T225215.png
security:
- kind: domain-security
  name: Logospell Domain Security
  slug: logospell-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: logospell-com
tags:
- Artificial Intelligence
- Image Generation
- MCP
- Software-as-a-Service
- Creative Tools
website: https://logospell.com/
---
