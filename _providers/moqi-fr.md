---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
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
    agent_skills: documented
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/moqi-fr/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/moqi-fr/plans/moqi-fr-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/moqi-fr-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/moqi-fr/llms/moqi-fr-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/moqi-fr-llms.txt
- group: agent
  href: https://artifacts.apis.io/moqi-fr/mcp/moqi-fr-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/moqi-fr-mcp.yml
- group: agent
  href: https://artifacts.apis.io/moqi-fr/well-known/moqi-fr-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/moqi-fr-well-known.yml
- group: other
  href: https://artifacts.apis.io/moqi-fr/hosts/moqi-fr-hosts.yml
  title: ''
  type: Hosts
  url: hosts/moqi-fr-hosts.yml
- group: other
  href: https://artifacts.apis.io/moqi-fr/vendors/moqi-fr-vendors.yml
  title: ''
  type: Vendors
  url: vendors/moqi-fr-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://moqi.fr/compte/support
- group: company
  title: ''
  type: Blog
  url: https://moqi.fr/blog
- group: auth
  href: https://artifacts.apis.io/moqi-fr/security/moqi-fr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/moqi-fr-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://moqi.fr/
- group: docs
  title: ''
  type: Documentation
  url: https://moqi.fr/developpeurs
- group: commercial
  title: ''
  type: Pricing
  url: https://moqi.fr/offre
- group: commercial
  title: ''
  type: TermsOfService
  url: https://moqi.fr/cgv
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://moqi.fr/confidentialite
- group: operate
  title: ''
  type: Contact
  url: https://moqi.fr/contact
coverage:
  checked: '2026-11-19'
  detail: Developer docs at https://moqi.fr/developpeurs are rendered client‑side JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://moqi.fr/developpeurs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-19'
description: Moqi is a French‑based SaaS that automatically clips long TikTok, Reels and YouTube videos into short, subtitled clips, and also generates images and short videos from text prompts. Users can create up to five clips per video for free, with paid plans offering more clips, longer durations, and commercial usage. The service is operated by an individual entrepreneur in Paris, France, and payments are made in euros via Stripe or Mollie. All generated content remains the user’s property, and invoices include VAT.
image: https://moqi.fr/opengraph-image
layout: provider
mcp_servers:
- description: Remote MCP server at moqi.fr requiring OAuth.
  name: Moqi MCP Server
  slug: moqi-fr-mcp-yml
modified: '2026-11-19'
name: Moqi
nav: Providers
network: true
overview: 'Moqi is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  Moqi''s developer surface includes support, engineering blog, documentation, pricing, and 12 more developer resources.'
plans:
- name: Moqi Plans Pricing
  plan_count: 1
  slug: moqi-fr-plans-pricing
random_paper: 19
score:
  band: emerging
  composite: 18.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 18.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.26
  coverage:
    artifact_dirs: 13
    catalog_earned: 30.0
    catalog_earned_first_party: 8.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 3.0
    developer_ergonomics: 22.6
    discoverability: 50.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 18.3
  provenance:
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Moqi Domain Security
  slug: moqi-fr-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: moqi-fr
tags:
- Company
website: https://moqi.fr/
---
