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
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: The private B2B API behind the Reeco Portal, where brands, importers and suppliers manage certifications, verify claims, trace materials and emit Ed25519-signed Digital Product Passports. The portal i
  name: Reeco API
  slug: reeco-api
- description: Reecopedia is Reeco's free, public, read-only MCP server over the primary EU texts on textile sustainability (ESPR and its implementing and delegated acts, the Digital Product Passport acts, CSRD, CBA
  name: Reecopedia MCP Server
  slug: reecopedia-mcp-server
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/reeco-eco/plans/reeco-eco-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/reeco-eco-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/reeco-eco/integrations/reeco-eco-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/reeco-eco-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/reeco-eco/well-known/reeco-eco-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/reeco-eco-well-known.yml
- group: agent
  href: https://artifacts.apis.io/reeco-eco/llms/reeco-eco-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/reeco-eco-llms.txt
- group: other
  href: https://artifacts.apis.io/reeco-eco/hosts/reeco-eco-hosts.yml
  title: ''
  type: Hosts
  url: hosts/reeco-eco-hosts.yml
- group: other
  href: https://artifacts.apis.io/reeco-eco/vendors/reeco-eco-vendors.yml
  title: ''
  type: Vendors
  url: vendors/reeco-eco-vendors.yml
- group: auth
  href: https://artifacts.apis.io/reeco-eco/security/reeco-eco-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/reeco-eco-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://reeco.eco/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.reeco.eco
- group: docs
  title: ''
  type: Documentation
  url: https://reeco.eco/reecopedia-mcp/
- group: commercial
  title: ''
  type: Pricing
  url: https://reeco.eco/ecosystem/
- group: operate
  title: ''
  type: Support
  url: https://reeco.eco/contact/
- group: company
  title: ''
  type: Blog
  url: https://reeco.eco/news/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/halleluiaman-ux
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://reeco.eco/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://reeco.eco/terms-of-use/
created: '2026-11-22'
description: Reeco provides a B2B SaaS platform that issues Digital Product Passports for textiles, verified in real time against primary certification sources. Leveraging AI, cryptographic signatures, and per‑garment mass‑balance calculations, Reeco ensures ESPR compliance, supports GRS, RCS and OCS certifications, and offers detailed sustainability indices such as durability, repairability and recyclability. The platform includes a regulatory search engine (Reecopedia) and integrates with EU bodies like CIRPASS‑2 and JRC, helping brands and suppliers achieve transparent, legally robust traceability across the supply chain.
image: https://reeco.eco/assets/img/og-default.png
layout: provider
mcp_servers:
- description: Remote MCP server at ia.reeco.eco; 8 tools listed.
  name: Reecopedia MCP Server
  slug: reecopedia-eu-textile-regulations-search
modified: '2026-12-03'
name: Reeco
nav: Providers
network: true
overview: 'Reeco is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Textile, Sustainability, Digital Product Passport, Verification, and Artificial Intelligence.


  Reeco''s developer surface includes documentation, pricing, support, engineering blog, and 12 more developer resources.'
plans:
- name: Reeco Plans Pricing
  plan_count: 3
  slug: reeco-eco-plans-pricing
random_paper: 2
score:
  band: emerging
  composite: 23.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.16
      facet: regulatory
      mean: 15.1
      score: 16.2
      weight: 0.15
    base: 23.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.8
  coverage:
    artifact_dirs: 11
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 76.7
    operational_transparency: 4.8
  previous_composite: 23.8
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Reeco Domain Security
  slug: reeco-eco-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: reeco-eco
tags:
- Textile
- Sustainability
- Digital Product Passport
- Verification
- Artificial Intelligence
website: https://reeco.eco/
---
