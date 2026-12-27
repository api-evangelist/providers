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
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: platform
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://www.mana.bio/
- group: company
  title: ''
  type: Blog
  url: https://www.mana.bio/news
- group: other
  title: ''
  type: Publications
  url: https://www.mana.bio/publications
- group: company
  title: ''
  type: Jobs
  url: https://www.mana.bio/jobs
- group: agent
  href: https://artifacts.apis.io/manabio/mcp/manabio-mcp.yml
  title: Mana.bio Site MCP
  type: MCPServer
  url: mcp/manabio-mcp.yml
- group: agent
  href: https://artifacts.apis.io/manabio/llms/manabio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/manabio-llms.txt
- group: auth
  href: https://artifacts.apis.io/manabio/security/manabio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/manabio-domain-security.yml
created: '2026-07-17'
description: Mana.bio is an AI-driven drug-delivery biotechnology company specializing in programmable lipid nanoparticles (LNPs) for nucleic-acid therapeutics and vaccines, including mRNA, DNA, and CRISPR-based gene therapy. The company runs a closed-loop design-build-test-learn platform that uses machine-learning models to design novel LNP candidates, synthesizes dozens of formulations weekly via high-throughput automation, screens them with comprehensive assays, and feeds results back to continuously improve its models — targeting precise, optimized extrahepatic delivery. Mana.bio also operates Mina (ChatLNP), an AI agent that helps scientists explore curated literature, predict LNP properties, and optimize formulations, plus an LNP patents / freedom-to-operate map. The company is backed by a16z. Mana.bio publishes no first-party developer or product API; its only public agent surface is a Wix Site MCP endpoint and an llms.txt on its site.
image: https://static.wixstatic.com/media/d7e63b_1d6eb702d51a4cdaad0396e94610de66~mv2.jpg/v1/fit/w_2500,h_1330,al_c/d7e63b_1d6eb702d51a4cdaad0396e94610de66~mv2.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at www.mana.bio over HTTP; 10 tools listed.
  name: Mana.bio Site MCP
  slug: mana-bio-site-visitor-assistant
modified: '2026-07-20'
name: Mana.bio
nav: Providers
network: true
overview: 'Mana.bio is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Drug Delivery, Lipid Nanoparticles, and Gene Therapy.


  Mana.bio''s developer surface includes engineering blog and 6 more developer resources.'
random_paper: 7
score:
  band: minimal
  composite: 4.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.95
      facet: regulatory
      mean: 15.1
      score: 2.1
      weight: 0.15
    base: 6.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.34
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 58.3
    operational_transparency: 0.0
  previous_composite: 4.3
  provenance:
    mcp: platform-generated
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/manabio/manabio-2026-07-25T230017.png
security:
- kind: domain-security
  name: Mana.bio Domain Security
  slug: manabio-domain-security
  summary_line: TLSv1.3 · HSTS
slug: manabio
tags:
- Company
- Biotechnology
- Drug Delivery
- Lipid Nanoparticles
- Gene Therapy
- Artificial Intelligence
- Machine Learning
- Genetic Medicine
- mRNA
website: https://www.mana.bio/
---
