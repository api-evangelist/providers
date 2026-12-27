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
    mcp_registry_listing: hosted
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: PepEvolution provides a curated marketplace for graded peptide sellers, offering independently verified lab results, discount codes, and licensed prescriber connections.
  name: PepEvolution API
  slug: pepevolution-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/pepevolution-com/llms/pepevolution-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pepevolution-com-llms.txt
- group: build
  href: https://artifacts.apis.io/pepevolution-com/mcp/pepevolution-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/pepevolution-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/pepevolution-com/mcp/pepevolution-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/pepevolution-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/pepevolution-com/hosts/pepevolution-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pepevolution-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/pepevolution-com/vendors/pepevolution-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pepevolution-com-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pepevolution.com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://pepevolution.com/news/peptide-lab-accreditation-illusion/
- group: company
  title: ''
  type: Blog
  url: https://pepevolution.com/blog
- group: auth
  href: https://artifacts.apis.io/pepevolution-com/security/pepevolution-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pepevolution-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pepevolution.com/
coverage:
  checked: '2026-11-20'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contract found despite documentation links.
  evidence:
  - status: 200
    url: https://pepevolution.com/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-20'
description: PepEvolution provides a curated marketplace for graded peptide sellers, offering independently verified lab results, discount codes, and licensed prescriber connections. The platform educates users with non‑medical‑advice content, aggregates over 400 clinics, telehealth services, and pharmacies, and ensures transparency through lab‑checked rankings from A+ to F. It serves both consumers seeking peptide therapy and professionals looking for reliable sourcing, emphasizing safety, compliance, and informed decision‑making across the peptide ecosystem.
image: https://pepevolution.com/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at pepevolution.com.
  name: PepEvolution MCP Server
  slug: pepevolution-com-mcp-yml
modified: '2026-11-20'
name: PepEvolution
nav: Providers
network: true
overview: 'PepEvolution is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Health, Marketplace, Peptides, Education, and Transparency.


  PepEvolution''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 6
score:
  band: minimal
  composite: 7.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 12.1
      score: 4.8
      weight: 0.15
    base: 8.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.9
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 68.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.9
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: PepEvolution Domain Security
  slug: pepevolution-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: pepevolution-com
tags:
- Health
- Marketplace
- Peptides
- Education
- Transparency
website: https://pepevolution.com/
---
