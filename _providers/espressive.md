---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''http://www.espressive.com/'', ''status'': 301, ''note'': ''declared website redirects to https://resolve.io/ — a different registrable domain (espressive.com -> resolve.io), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
- group: company
  title: ''
  type: Blog
  url: https://resolve.io/blog
- group: company
  title: ''
  type: Website
  url: http://www.espressive.com/
- group: other
  title: ''
  type: Product
  url: https://resolve.io/it-automation-platform
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://go.resolve.io/hubfs/Documents/Espressive/Espressive-Privacy-Policy.pdf
- group: auth
  href: https://artifacts.apis.io/espressive/security/espressive-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/espressive-domain-security.yml
- group: other
  href: https://artifacts.apis.io/espressive/privacy/espressive-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/espressive-privacy-policy.yml
created: '2026-07-17'
description: Espressive is an enterprise conversational-AI company whose flagship product, Barista, is a GenAI-based virtual support agent that automates the resolution of employee questions, issues, and requests across IT service management (ITSM), HR, and other internal help desks. Barista connects natural-language employee requests to automation by integrating with any REST-API-enabled third-party system (ServiceNow, Jira, Slack, Teams, Okta, Workday, Microsoft 365) via its Integration Designer and Barista Integration Marketplace, and reports employee adoption rates of 80-85% with 50-70% reductions in help-desk call volume. Espressive was acquired by Resolve (resolve.io) in September 2025 and folded into Resolve's agentic automation and orchestration platform; the standalone www.espressive.com surface now redirects to resolve.io. Espressive exposes no public developer API of its own -- Barista is a consumer of customer REST APIs, and product/developer documentation sits behind the Espressive
  support portal.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/espressive.png
layout: provider
modified: '2026-10-06'
name: Espressive
nav: Providers
network: true
overview: 'Espressive is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Conversational AI, Virtual Agents, ITSM, and Employee Experience.


  Espressive''s developer surface includes engineering blog and 5 more developer resources.'
random_paper: 17
score:
  band: minimal
  composite: 6.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.54
      facet: regulatory
      mean: 17.9
      score: 7.6
      weight: 0.15
    base: 7.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.3
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 6.3
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 7.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/espressive/espressive-2026-07-25T213629.png
security:
- kind: domain-security
  name: Espressive Domain Security
  slug: espressive-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: espressive
tags:
- Company
- Conversational AI
- Virtual Agents
- ITSM
- Employee Experience
- Enterprise AI
- LLM
- Automation
- Help Desk
website: http://www.espressive.com/
---
