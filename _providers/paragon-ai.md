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
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/paragon-ai/hosts/paragon-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/paragon-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/paragon-ai/integrations/paragon-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/paragon-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/paragon-ai/vendors/paragon-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/paragon-ai-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://sales.paragon.ai/
- group: start
  title: ''
  type: Login
  url: https://app.paragon.ai/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sales.paragon.ai/privacy-policy/
- group: operate
  title: ''
  type: Support
  url: https://sales.paragon.ai/contact-us/
- group: auth
  href: https://artifacts.apis.io/paragon-ai/security/paragon-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/paragon-ai-domain-security.yml
coverage:
  checked: '2026-12-23'
  detail: Paragon AI (formerly Pilot AI) is a sales call recorder sold by demo booking; its site sales.paragon.ai publishes only a homepage, contact form and privacy policy, app.paragon.ai is a login-only SPA, and no docs, developer, status or API reference host exists.
  evidence:
  - status: 200
    url: https://sales.paragon.ai/
  - status: 200
    url: https://sales.paragon.ai/sitemap.xml
  - status: 200
    url: https://app.paragon.ai/
  - status: 500
    url: https://api.paragon.ai/
  - status: 404
    url: https://sales.paragon.ai/llms.txt
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Paragon AI (formerly Pilot AI) is a Y Combinator-backed sales call assistant that records and transcribes sales calls on Zoom, Microsoft Teams, Google Meet and Webex, prepares reps before each call, generates AI call notes, Q&A and follow-up emails, and automatically fills custom fields in Salesforce, HubSpot, Pipedrive and Zoho CRM records. Its privacy policy is issued by Omnicorp Inc. No public developer API, SDK or MCP server is published.
image: https://sales.paragon.ai/assets/og-image.jpg
layout: provider
modified: '2026-12-23'
name: Paragon AI
nav: Providers
network: true
overview: 'Paragon AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Sales, CRM, Artificial Intelligence, and Call Recording.


  Paragon AI''s developer surface includes support and 7 more developer resources.'
random_paper: 31
score:
  band: minimal
  composite: 8.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.59
      facet: regulatory
      mean: 15.1
      score: 4.5
      weight: 0.15
    base: 9.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.99
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Paragon AI Domain Security
  slug: paragon-ai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: paragon-ai
tags:
- Company
- Sales
- CRM
- Artificial Intelligence
- Call Recording
- Conversation Intelligence
- Revenue Intelligence
website: https://sales.paragon.ai/
---
