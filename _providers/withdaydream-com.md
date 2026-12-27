---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/withdaydream-com/llms/withdaydream-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/withdaydream-com-llms.txt
- group: other
  href: https://artifacts.apis.io/withdaydream-com/hosts/withdaydream-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/withdaydream-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/withdaydream-com/vendors/withdaydream-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/withdaydream-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/withdaydream-com/security/withdaydream-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/withdaydream-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.withdaydream.com
- group: start
  title: ''
  type: GettingStarted
  url: https://www.withdaydream.com/get-started
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.withdaydream.com/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://www.withdaydream.com/library
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/withdaydream
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/withdaydream/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.withdaydream.com/privacy-policy
coverage:
  checked: '2026-12-24'
  detail: Daydream is an SEO/AI-search agency whose site offers only a 'Book a call' form and a lead-gated visibility dashboard; its llms.txt, sitemap and GitHub org (one fork) name no API, docs host or developer program, and api.withdaydream.com serves no contract.
  evidence:
  - status: 200
    url: https://www.withdaydream.com/llms.txt
  - status: 200
    url: https://www.withdaydream.com/sitemap.xml
  - status: 308
    url: https://www.withdaydream.com/pricing
  - status: 200
    url: https://github.com/withdaydream
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: Daydream (daydream Labs, Inc., San Francisco) is an SEO and AI search agency that combines a proprietary methodology with AI agents and dedicated experts to grow a company's organic search traffic and its visibility in answers from AI assistants such as ChatGPT, Claude and Perplexity. Its work covers keyword strategy, technical SEO, content, programmatic pages, authority building and making websites readable by AI agents (Markdown page versions, structured data, llms.txt). It offers a free AI visibility dashboard and engagements booked through a sales call; it does not publish a public developer API.
image: https://www.withdaydream.com/og/home.png
layout: provider
modified: '2026-12-24'
name: Daydream
nav: Providers
network: true
overview: 'Daydream is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, SEO, AI Search, Generative Engine Optimization, and Marketing Agency.


  Daydream''s developer surface includes getting-started guide, engineering blog, and 9 more developer resources.'
plans:
- name: Daydream Plans Pricing
  plan_count: 0
  slug: withdaydream-com-plans-pricing
random_paper: 7
score:
  band: minimal
  composite: 9.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 10.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.84
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 55.4
    operational_transparency: 4.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Daydream Domain Security
  slug: withdaydream-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: withdaydream-com
tags:
- Company
- SEO
- AI Search
- Generative Engine Optimization
- Marketing Agency
- Content Marketing
website: https://www.withdaydream.com
---
