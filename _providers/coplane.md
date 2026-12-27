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
- group: auth
  href: https://artifacts.apis.io/coplane/security/coplane-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/coplane-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/coplane/llms/coplane-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/coplane-llms.txt
- group: company
  title: ''
  type: Website
  url: https://coplane.com
- group: company
  title: ''
  type: Blog
  url: https://coplane.com/perspectives
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://coplane.com/legal/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/coplane
- group: auth
  title: ''
  type: Compliance
  url: https://coplane.com
- group: other
  title: ''
  type: X
  url: https://x.com/coplane
- group: other
  href: https://artifacts.apis.io/coplane/privacy/coplane-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/coplane-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/coplane/compliance/coplane-compliance.yml
  title: ''
  type: Attestations
  url: compliance/coplane-compliance.yml
created: '2026-07-17'
description: CoPlane is a San Francisco-based enterprise software company building an AI-native intelligent operations layer for the back office of essential enterprises. The platform combines AI agents with deterministic business rules on a durable workflow engine to automate high-friction, exception-heavy processes across finance, procurement, and operations — including invoice intake, PO matching, vendor onboarding, cash application, billing, collections, bank and account reconciliation, close processes, and variance analysis. CoPlane runs inside the customer's own cloud environment and interoperates with existing enterprise systems (SAP, Workday, Coupa) across Source-to-Pay, Quote-to-Cash, and Record-to-Report workflows without a rip-and-replace migration. Founded in 2024, the company raised a $14M seed round in November 2025 led by Ribbit Capital with participation from Stripe, Optum Ventures, and Terrain. This profile was surfaced as a Ribbit Capital portfolio company and added to
  the API Evangelist network for enrichment; CoPlane does not currently publish a public developer API, OpenAPI, or developer portal.
image: https://coplane.com/OG.png
layout: provider
modified: '2026-07-18'
name: CoPlane
nav: Providers
network: true
overview: 'CoPlane is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Enterprise Software, Back Office Automation, AI Agents, and Workflow Automation.


  CoPlane''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 18
score:
  band: minimal
  composite: 10.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.85
      facet: regulatory
      mean: 15.1
      score: 9.4
      weight: 0.15
    base: 11.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.45
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 10.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/coplane/coplane-2026-07-25T210409.png
security:
- kind: domain-security
  name: CoPlane Domain Security
  slug: coplane-domain-security
  summary_line: TLSv1.3
slug: coplane
tags:
- Company
- Enterprise Software
- Back Office Automation
- AI Agents
- Workflow Automation
- Finance Operations
- Procurement
- ERP
website: https://coplane.com
---
