---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://bluebirds.com'', ''status'': 301, ''note'': ''declared website redirects to https://www.salesforce.com/sales/prospecting/agent/?bc=DB — a different registrable domain (bluebirds.com -> salesforce.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
  href: https://artifacts.apis.io/bluebirds/plans/bluebirds-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bluebirds-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/bluebirds/security/bluebirds-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bluebirds-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bluebirds.com
coverage:
  checked: '2026-08-13'
  detail: Salesforce completed its acquisition of Bluebirds and every path on bluebirds.com — including /openapi.json, /llms.txt, /pricing and every /.well-known/ path — now answers a blanket HTTP 301 to Salesforce's AI prospecting agent page from an AWS redirect service, while the former app host app.bluebirds.com resolves but resets the TLS handshake.
  evidence:
  - status: 301
    url: https://bluebirds.com/openapi.json
  - status: 301
    url: https://bluebirds.com/.well-known/agent-card.json
  - status: 301
    url: https://bluebirds.com/pricing
  - status: 0
    url: https://app.bluebirds.com/
  reason: defunct
  state: none
created: '2026-07-17'
description: 'Bluebirds was an AI-powered outbound sales and go-to-market (GTM) prospecting platform, founded in 2022 by Rohan Punamia (CEO) and Kunal Punera (CTO). The product helped sales teams create, test, and scale AI-driven prospecting triggers, combining LinkedIn signals with first-party CRM data and de-anonymized web traffic so representatives could target and personalize outreach in a unified workflow. Bluebirds was seed-funded by Lightspeed Venture Partners (invested 2023). Salesforce announced a definitive agreement to acquire Bluebirds in August 2025 and folded the prospecting agent into Sales Cloud and Agentforce, with integration expected complete by the end of Salesforce fiscal Q3 2026. The absorption is now complete: as of August 2026 every path on bluebirds.com — including /pricing, /docs and every /.well-known/ path — answers HTTP 301 to Salesforce''s AI prospecting agent page from an AWS redirect service, api./docs./developer./status./trust subdomains do not resolve, and
  the former application host app.bluebirds.com resolves but resets the TLS handshake. Bluebirds therefore exposes no public developer or API surface of its own; the prospecting capability is now reached through Salesforce, and this profile is identity-only.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bluebirds.png
layout: provider
modified: '2026-08-13'
name: Bluebirds
nav: Providers
network: true
overview: Bluebirds is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Sales, Go-To-Market, Prospecting, and Sales Intelligence.
plans:
- name: Bluebirds Plans Pricing
  plan_count: 0
  slug: bluebirds-plans-pricing
random_paper: 36
score:
  band: minimal
  composite: 3.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.8
      facet: regulatory
      mean: 15.1
      score: 3.1
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.02
  coverage:
    artifact_dirs: 5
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
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 3.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bluebirds/bluebirds-2026-07-25T203443.png
security:
- kind: domain-security
  name: Bluebirds Domain Security
  slug: bluebirds-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: bluebirds
tags:
- Company
- Sales
- Go-To-Market
- Prospecting
- Sales Intelligence
- Outbound Sales
- Artificial Intelligence
- Software-as-a-Service
- Lead Generation
website: https://bluebirds.com
---
