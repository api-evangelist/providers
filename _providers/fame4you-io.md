---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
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
    auth_clarity: open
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 15.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Free, stateless, unauthenticated remote Model Context Protocol server (Streamable HTTP, JSON-RPC 2.0) that runs live technical SEO and GEO audits of any public website, compares two websites head to h
  name: Fame4You SEO & GEO Website Check MCP Server
  slug: fame4you-seo-geo-website-check-mcp
artifact_total: 6
common:
- group: operate
  href: https://artifacts.apis.io/fame4you-io/rate-limits/fame4you-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/fame4you-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/fame4you-io/plans/fame4you-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fame4you-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/fame4you-io/conventions/fame4you-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/fame4you-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/fame4you-io/authentication/fame4you-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fame4you-io-authentication.yml
- group: agent
  href: https://artifacts.apis.io/fame4you-io/llms/fame4you-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fame4you-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/fame4you-io/well-known/fame4you-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fame4you-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/fame4you-io/hosts/fame4you-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/fame4you-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/fame4you-io/vendors/fame4you-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/fame4you-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/fame4you-io/security/fame4you-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fame4you-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fame4you.io/
- group: docs
  title: ''
  type: Documentation
  url: https://www.fame4you.io/agents.md
- group: company
  title: ''
  type: Blog
  url: https://www.fame4you.io/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Keystroke-droid
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.fame4you.io/datenschutz
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.fame4you.io/agb
- group: commercial
  title: ''
  type: Pricing
  url: https://www.fame4you.io/#pricing
- group: operate
  title: ''
  type: Support
  url: https://www.fame4you.io/#contact
- group: other
  title: ''
  type: AITransparency
  url: https://www.fame4you.io/impressum#ki-hinweis
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.fame4you.io/datenschutz
created: '2026-12-25'
description: Fame4You is an AI and digital agency from Herne in Germany's Ruhr region, run by Houssni Chaht, building custom Next.js websites, technical SEO and GEO (visibility in Google AI Overviews, ChatGPT, Perplexity and Gemini), AI agents with a company app, 24/7 AI phone assistants, n8n automations and AI video for small and mid-sized businesses in the DACH region. It operates a free, public, read-only remote MCP server, the SEO & GEO Website Check (io.fame4you/website-check-mcp in the official MCP Registry), that audits any public website for AI crawler access, canonicals, sitemaps, JSON-LD entities and server-rendered readability, and compares results with its open Ruhrgebiet SME benchmark.
image: https://www.fame4you.io/assets/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at www.fame4you.io over streamable HTTP; 5 tools listed.
  name: Fame4You SEO & GEO Website-Check MCP Server
  slug: fame4you-website-check-mcp
modified: '2026-12-25'
name: Fame4You
nav: Providers
network: true
overview: 'Fame4You is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, SEO, Generative Engine Optimization, MCP, and Website Audit.


  Fame4You''s developer surface includes authentication, documentation, engineering blog, pricing, support, and 14 more developer resources.'
plans:
- name: Fame4You Plans Pricing
  plan_count: 5
  slug: fame4you-io-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 1
  name: Fame4You Rate Limits
  slug: fame4you-io-rate-limits
score:
  band: thin
  composite: 27.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.74
      facet: regulatory
      mean: 15.1
      score: 20.0
      weight: 0.15
    base: 26.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.13
  coverage:
    artifact_dirs: 12
    catalog_earned: 57.0
    catalog_earned_first_party: 20.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 75.0
    operational_transparency: 23.8
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Fame4You Authentication
  slug: fame4you-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Fame4You Domain Security
  slug: fame4you-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: fame4you-io
tags:
- Company
- SEO
- Generative Engine Optimization
- MCP
- Website Audit
- AI Agency
- Web Design
- Germany
website: https://fame4you.io/
---
