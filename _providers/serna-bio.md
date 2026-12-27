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
  band: human-only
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/serna-bio/hosts/serna-bio-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/serna-bio-hosts.yml
- group: other
  href: https://artifacts.apis.io/serna-bio/vendors/serna-bio-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/serna-bio-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.serna.bio/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.serna.bio/privacy-policy
- group: company
  title: ''
  type: Website
  url: https://www.serna.bio/
- group: auth
  href: https://artifacts.apis.io/serna-bio/security/serna-bio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/serna-bio-domain-security.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.serna.bio/news
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sernabio
- group: company
  title: ''
  type: Twitter
  url: https://x.com/serna_bio
coverage:
  checked: '2026-12-23'
  detail: www.serna.bio is a Webflow marketing site for an RNA small-molecule drug discovery company whose platform and TRIM-AI agent are reached only through a bd@serna.bio partnership contact; no docs host, API host (api.serna.bio does not resolve), llms.txt, OpenAPI, MCP or agent card exists.
  evidence:
  - status: 200
    url: https://www.serna.bio/
  - status: 200
    url: https://www.serna.bio/rna-agent
  - status: 200
    url: https://www.serna.bio/partners
  - status: 404
    url: https://www.serna.bio/llms.txt
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Serna Bio is a Y Combinator-backed drug discovery company developing small molecules that control protein expression through RNA biology, targeting functional RNA motifs to downregulate or upregulate protein expression and modulate RNA splicing. Its AI-native discovery platform (Orion RNA structure atlas, Polaris, Ara) and the TRIM-AI RNA agent are offered to pharma partners through target validation, co-development, platform access and data licensing engagements arranged with its business development team; it publishes no public developer API.
image: https://cdn.prod.website-files.com/6911988f164399fade632d5b/698c9d587d55708f6559d193_serna-webclip%20(2).png
layout: provider
modified: '2026-12-23'
name: Serna Bio
nav: Providers
network: true
overview: Serna Bio is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Drug Discovery, RNA, and Small Molecule.
random_paper: 16
score:
  band: minimal
  composite: 7.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.72
      facet: regulatory
      mean: 12.1
      score: 7.3
      weight: 0.15
    base: 8.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.68
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Serna Bio Domain Security
  slug: serna-bio-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: serna-bio
tags:
- Company
- Biotechnology
- Drug Discovery
- RNA
- Small Molecule
- Artificial Intelligence
- Life Sciences
website: https://www.serna.bio/
---
