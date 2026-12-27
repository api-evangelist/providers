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
- group: auth
  href: https://artifacts.apis.io/mona-ai/security/mona-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mona-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.mona-ai.de
- group: company
  title: ''
  type: Blog
  url: https://www.mona-ai.de/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://www.mona-ai.de/blog-feed.xml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.mona-ai.de/pricing
- group: operate
  title: ''
  type: Support
  url: https://www.mona-ai.de/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mona-ai.de/datenschutz
- group: commercial
  title: ''
  type: LegalNotice
  url: https://www.mona-ai.de/impressum
- group: start
  title: ''
  type: Login
  url: https://agents.monaai.de/login
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/mona-ai-gmbh
- group: agent
  href: https://artifacts.apis.io/mona-ai/llms/mona-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mona-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/mona-ai/mcp/mona-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/mona-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/mona-ai/well-known/mona-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mona-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/mona-ai/privacy/mona-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mona-ai-privacy-policy.yml
created: '2026-07-17'
description: 'Mona AI GmbH (mona-ai.de) is a German AI recruiting-automation company backed by Earlybird. Its platform combines AI agents and digital avatars to automate recruiting and HR processes for staffing agencies and enterprises: 24/7 candidate outreach, automated pre-qualification and candidate-profile generation, and "digital branch" structures — built to be fully GDPR- and EU-AI-Act-compliant. Products include MONA Recruiting, MONA Recruiting Light, MONA Agents, MONA Digital Branch, MONA Consulting and MONA ARS, an autonomous prompt-driven recruiting system that sources, screens, schedules and reports automatically. The website is Wix-hosted and exposes a Wix Site MCP endpoint plus an llms.txt for AI-agent access; the recruiting product itself runs behind a login and does not publish a public developer API, SDK or OpenAPI.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/mona-ai.png
layout: provider
mcp_servers:
- description: Hosted Model Context Protocol (MCP) server automatically provided by the Wix platform for the mona-ai.de website. It lets AI agents connect directly to read live, current website content and act on be
  name: Mona AI Site MCP
  slug: mona-ai-site-mcp
modified: '2026-07-20'
name: Mona Ai
nav: Providers
network: true
overview: 'Mona Ai is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Recruiting, Human Resources, AI Agents, and Automation.


  Mona Ai''s developer surface includes engineering blog, pricing, support, and 11 more developer resources.'
random_paper: 34
score:
  band: emerging
  composite: 11.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.64
      facet: regulatory
      mean: 18.8
      score: 7.9
      weight: 0.15
    base: 13.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.65
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 7.0
    discoverability: 55.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 11.6
  provenance:
    mcp: platform-generated
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mona-ai/mona-ai-2026-08-07T184132.png
security:
- kind: domain-security
  name: Mona Ai Domain Security
  slug: mona-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mona-ai
tags:
- Company
- Recruiting
- Human Resources
- AI Agents
- Automation
- Germany
- MCP
website: https://www.mona-ai.de
---
