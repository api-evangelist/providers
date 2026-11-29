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
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 10.6
  scored_at: '2026-11-28'
api_count: 1
apis:
- description: Reeco provides a B2B SaaS platform for Digital Product Passports; the API is documented behind a developer portal but access is blocked by bot protection.
  name: Reeco API
  slug: reeco-api
artifact_total: 2
common:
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
  url: https://portal.reeco.eco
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
modified: '2026-11-22'
name: Reeco
nav: Providers
network: true
overview: 'Reeco is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Textile, Sustainability, Digital Product Passport, Verification, and Artificial Intelligence.


  Reeco''s developer surface includes documentation, support, engineering blog, and 10 more developer resources.'
random_paper: 24
score:
  band: emerging
  composite: 15.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.36
      facet: regulatory
      mean: 15.1
      score: 12.7
      weight: 0.15
    base: 15.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.33
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 26.2
    discoverability: 64.3
    operational_transparency: 4.8
  previous_composite: 15.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.7
  schema_version: 0.30.0
  scored_at: '2026-11-28'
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
