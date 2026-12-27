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
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 8.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Provides a free, account‑free web tool that extracts public YouTube captions and exports them in multiple formats. No authentication required.
  name: CleanTranscript API
  slug: cleantranscript-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/cleantranscript-com/plans/cleantranscript-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cleantranscript-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/cleantranscript-com/llms/cleantranscript-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cleantranscript-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/cleantranscript-com/mcp/cleantranscript-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/cleantranscript-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/cleantranscript-com/well-known/cleantranscript-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cleantranscript-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/cleantranscript-com/hosts/cleantranscript-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cleantranscript-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/cleantranscript-com/vendors/cleantranscript-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cleantranscript-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/cleantranscript-com/security/cleantranscript-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cleantranscript-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cleantranscript.com
- group: docs
  title: ''
  type: Documentation
  url: https://cleantranscript.com/mcp
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cleantranscript.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cleantranscript.com/terms
- group: commercial
  title: ''
  type: Pricing
  url: https://cleantranscript.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://cleantranscript.com/contact
- group: start
  title: ''
  type: GettingStarted
  url: https://cleantranscript.com/about
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cleantranscript.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cleantranscript.com/terms
coverage:
  checked: '2026-12-15'
  detail: MCP documentation page is a JavaScript‑rendered site with no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://cleantranscript.com/mcp
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-15'
description: CleanTranscript provides a free, account‑free web tool that extracts public YouTube captions and exports them in multiple formats such as SRT, WebVTT, plain text, Markdown, CSV, and Word. Users can paste any public YouTube link—including standard watch URLs, short links, Shorts, live streams, and embed URLs—to instantly view, copy, or download the transcript. The service operates without requiring sign‑in, storing data, or installing extensions, and it clearly reports when captions are unavailable. CleanTranscript also offers an MCP server for batch processing and integrates AI study tools for prompt generation.
image: https://cleantranscript.com/og-card.png
layout: provider
mcp_servers:
- description: Remote MCP server at cleantranscript.com.
  name: CleanTranscript MCP Server
  slug: cleantranscript-com-mcp-yml
modified: '2026-12-15'
name: CleanTranscript
nav: Providers
network: true
overview: 'CleanTranscript is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include YouTube, Transcript, Export, and No-Login.


  CleanTranscript''s developer surface includes documentation, pricing, support, getting-started guide, and 12 more developer resources.'
plans:
- name: CleanTranscript Plans Pricing
  plan_count: 1
  slug: cleantranscript-com-plans-pricing
random_paper: 17
score:
  band: emerging
  composite: 19.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.94
      facet: regulatory
      mean: 15.1
      score: 8.8
      weight: 0.15
    base: 20.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.53
  coverage:
    artifact_dirs: 8
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 68.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.5
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: CleanTranscript Domain Security
  slug: cleantranscript-com-domain-security
  summary_line: TLSv1.3
slug: cleantranscript-com
tags:
- YouTube
- Transcript
- Export
- No-Login
website: https://cleantranscript.com
---
