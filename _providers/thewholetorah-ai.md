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
    well_known_catalog: false
  schema_version: '0.2'
  score: 5.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API providing Torah lessons, audio, and AI-driven Q&A across six languages.
  name: TheWholeTorah API
  slug: thewholetorah-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/thewholetorah-ai/llms/thewholetorah-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/thewholetorah-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/thewholetorah-ai/mcp/thewholetorah-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/thewholetorah-ai-mcp.yml
- group: other
  href: https://artifacts.apis.io/thewholetorah-ai/hosts/thewholetorah-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/thewholetorah-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/thewholetorah-ai/vendors/thewholetorah-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/thewholetorah-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/thewholetorah-ai/security/thewholetorah-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/thewholetorah-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://thewholetorah.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://www.thewholetorah.ai/en
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.thewholetorah.ai/en/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.thewholetorah.ai/en/terms
- group: operate
  title: ''
  type: Contact
  url: https://www.thewholetorah.ai/en/contact
created: '2026-11-26'
description: TheWholeTorah.ai provides adaptive, multilingual learning experiences for the entire Torah. It offers structured lessons, audio, and AI‑driven Q&A across six languages, covering Chassidus, Mishnah, Nach, and classical sources, aiming to make Torah study accessible to beginners and scholars alike.
image: https://www.thewholetorah.ai/opengraph-image?a4b5c3f58d675086
layout: provider
mcp_servers:
- description: Remote MCP server at www.thewholetorah.ai.
  name: TheWholeTorah.ai MCP Server
  slug: thewholetorah-ai-mcp-yml
modified: '2026-11-26'
name: TheWholeTorah.ai
nav: Providers
network: true
overview: 'TheWholeTorah.ai is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, Artificial Intelligence, Multilingual, and Torah.


  TheWholeTorah.ai''s developer surface includes documentation and 9 more developer resources.'
random_paper: 13
score:
  band: emerging
  composite: 11.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 18.4
      score: 9.0
      weight: 0.15
    base: 12.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.35
  coverage:
    artifact_dirs: 8
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.4
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: TheWholeTorah.ai Domain Security
  slug: thewholetorah-ai-domain-security
  summary_line: TLSv1.3 · HSTS
slug: thewholetorah-ai
tags:
- Company
- Education
- Artificial Intelligence
- Multilingual
- Torah
website: https://thewholetorah.ai/
---
