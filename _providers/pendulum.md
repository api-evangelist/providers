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
    agent_skills: documented
    agentic_access: false
    agentic_commerce: platform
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
  score: 22.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Blog
  url: https://pendulumlife.com/blogs/news
- group: company
  title: ''
  type: BlogRSS
  url: https://pendulumlife.com/blogs/news.atom
- group: auth
  href: https://artifacts.apis.io/pendulum/security/pendulum-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pendulum-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pendulumlife.com
- group: agent
  href: https://artifacts.apis.io/pendulum/well-known/pendulum-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pendulum-well-known.yml
- group: agent
  href: https://artifacts.apis.io/pendulum/mcp/pendulum-mcp.yml
  title: Pendulum store UCP commerce (Shopify)
  type: MCPServer
  url: mcp/pendulum-mcp.yml
- group: agent
  href: https://artifacts.apis.io/pendulum/llms/pendulum-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pendulum-llms.txt
- group: agent
  href: https://artifacts.apis.io/pendulum/skills/_index.yml
  title: Shop the Pendulum store as an agent (UCP)
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pendulumlife.com/policies/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pendulumlife.com/policies/terms-of-service
- group: commercial
  href: https://artifacts.apis.io/pendulum/terms/pendulum-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/pendulum-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/pendulum/privacy/pendulum-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/pendulum-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/pendulum/eligibility/pendulum-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/pendulum-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/pendulum/ai-preferences/pendulum-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/pendulum-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/pendulum/data-license/pendulum-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/pendulum-data-license.yml
created: '2026-07-17'
description: Pendulum (Pendulum Therapeutics, pendulumlife.com) is a microbiome-management and metabolic-health company that develops clinically validated probiotic supplements built on novel, patented anaerobic microbial strains such as Akkermansia muciniphila. Its consumer products - including Glucose Control, Metabolic Daily, Akkermansia, and a GLP-1 probiotic - are formulated to fuel and maintain the gut lining, support immunity, relieve gas and bloating, and help keep blood glucose in a healthy range, differentiated by double-blind, placebo-controlled clinical trials rather than off-the-shelf probiotic blends. Pendulum is a direct-to-consumer health and supplement brand and is a portfolio company of DCVC; it does not currently publish a public developer API surface.
image: https://pendulumlife.com/favicon.ico
layout: provider
mcp_servers:
- description: Remote MCP server at pendulumlife.com over HTTP; 5 tools listed.
  name: Pendulum store UCP commerce (Shopify)
  slug: pendulum-ucp-shopping
modified: '2026-10-06'
name: Pendulum
nav: Providers
network: true
overview: 'Pendulum is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Microbiome, Probiotics, and Metabolic Health.


  Pendulum''s developer surface includes engineering blog and 14 more developer resources.'
random_paper: 34
score:
  band: emerging
  composite: 14.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 12.1
      score: 12.2
      weight: 0.15
    base: 14.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.09
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 58.3
    operational_transparency: 0.0
  previous_composite: 14.1
  provenance:
    mcp: platform-generated
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/pendulum/pendulum-2026-09-02T150957.png
security:
- kind: domain-security
  name: Pendulum Domain Security
  slug: pendulum-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pendulum
tags:
- Company
- Health
- Microbiome
- Probiotics
- Metabolic Health
- Consumer Health
- Supplements
- Direct to Consumer
website: https://pendulumlife.com
---
