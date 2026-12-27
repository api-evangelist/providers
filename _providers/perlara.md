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
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 27.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote Model Context Protocol server that the Wix platform runs for archive2.perlara.com, the Perlara 2.0 Guided Cures archive site. Anonymous clients can connect and list tools for reading site conte
  name: Perlara Archive Site MCP (Wix)
  slug: perlara-archive-site-mcp
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/perlara/llms/perlara-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/perlara-llms.txt
- group: agent
  href: https://artifacts.apis.io/perlara/mcp/perlara-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/perlara-mcp.yml
- group: agent
  href: https://artifacts.apis.io/perlara/well-known/perlara-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/perlara-well-known.yml
- group: other
  href: https://artifacts.apis.io/perlara/hosts/perlara-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/perlara-hosts.yml
- group: other
  href: https://artifacts.apis.io/perlara/vendors/perlara-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/perlara-vendors.yml
- group: auth
  href: https://artifacts.apis.io/perlara/security/perlara-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/perlara-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.perlara.com/
- group: company
  title: ''
  type: Blog
  url: https://perlara.substack.com/
- group: operate
  title: ''
  type: Support
  url: https://www.perlara.com/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://archive2.perlara.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://archive2.perlara.com/terms-of-use
created: '2026-12-23'
description: Perlara (Perlara PBC, founded 2014 as the first Public Benefit Corporation in drug discovery) is a full-stack drug discovery and development company for inherited metabolic diseases such as congenital disorders of glycosylation, mitochondrial disorders, GPI-anchor defects and tRNA-synthetase syndromes, using yeast disease models for drug repurposing and partnering with patient families and foundations. It publishes a public-preview screening data portal (an interactive HTML dashboard, no API or download). Its only machine-callable surface is the Wix-provided site MCP server on its Perlara 2.0 archive site, archive2.perlara.com; it runs no developer program. Backed by Y Combinator.
image: https://cdn.prod.website-files.com/69f3f2d7b3dc7068ea40d466/6a03681af7d1585e307456c8_perlara-og-image-exact-logo.png
layout: provider
mcp_servers:
- description: Remote MCP server at archive2.perlara.com over streamable HTTP; 10 tools listed.
  name: Site Visitor Assistant for site "Perlara" (https://archive2.perlara.com/_api/mcp)
  slug: site-visitor-assistant-for-site-perlara-https-archive2-perlara-com-api-mcp
modified: '2026-12-23'
name: Perlara
nav: Providers
network: true
overview: 'Perlara is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Drug Discovery, Rare Disease, and Healthcare.


  Perlara''s developer surface includes engineering blog, support, and 9 more developer resources.'
plans:
- name: Perlara Plans Pricing
  plan_count: 0
  slug: perlara-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 0
  name: Perlara Rate Limits
  slug: perlara-rate-limits
score:
  band: emerging
  composite: 15.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 12.1
      score: 12.2
      weight: 0.15
    base: 15.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.18
  coverage:
    artifact_dirs: 11
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 85.0
    operational_transparency: 0.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Perlara Domain Security
  slug: perlara-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: perlara
tags:
- Company
- Biotechnology
- Drug Discovery
- Rare Disease
- Healthcare
- Public Benefit Corporation
- MCP
website: https://www.perlara.com/
---
