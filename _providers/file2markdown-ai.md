---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/file2markdown-ai/plans/file2markdown-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/file2markdown-ai-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/file2markdown-ai/llms/file2markdown-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/file2markdown-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/file2markdown-ai/hosts/file2markdown-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/file2markdown-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/file2markdown-ai/vendors/file2markdown-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/file2markdown-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.file2markdown.ai/terms
- group: start
  title: ''
  type: SignUp
  url: https://www.file2markdown.ai/signup?redirect=%2Fpricing%3Fintent%3Dupgrade
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.file2markdown.ai/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.file2markdown.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.file2markdown.ai/blog
- group: auth
  href: https://artifacts.apis.io/file2markdown-ai/security/file2markdown-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/file2markdown-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://file2markdown.ai/
coverage:
  checked: '2026-11-07'
  detail: Provider's website offers HTML docs but no machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL contracts.
  evidence:
  - status: 200
    url: https://www.file2markdown.ai/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-07'
description: 'No-code file to Markdown converter for AI: turn PDF, DOCX, PPTX, Excel, HTML, EPUB, and more into clean Markdown for ChatGPT, Claude, NotebookLM, Obsidian, and RAG pipelines. Free, fast, and private. No install, nothing stored.'
image: https://www.file2markdown.ai/opengraph-image?7affce06fa74272a
layout: provider
modified: '2026-11-07'
name: file2markdown
nav: Providers
network: true
overview: 'file2markdown is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include File Conversion, Artificial Intelligence, No-Code, Markdown, and Document Processing.


  file2markdown''s developer surface includes signup flow, pricing, engineering blog, and 8 more developer resources.'
plans:
- name: file2markdown Plans Pricing
  plan_count: 2
  slug: file2markdown-ai-plans-pricing
random_paper: 20
score:
  band: emerging
  composite: 16.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.61
      facet: regulatory
      mean: 15.1
      score: 11.0
      weight: 0.15
    base: 16.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.03
  coverage:
    artifact_dirs: 11
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: file2markdown Domain Security
  slug: file2markdown-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: file2markdown-ai
tags:
- File Conversion
- Artificial Intelligence
- No-Code
- Markdown
- Document Processing
website: https://file2markdown.ai/
---
