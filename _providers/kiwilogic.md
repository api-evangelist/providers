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
  href: https://artifacts.apis.io/kiwilogic/security/kiwilogic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kiwilogic-domain-security.yml
- group: company
  title: Kiwilogic website (302 redirect to Teneo.ai)
  type: Website
  url: http://www.kiwilogic.com/
- group: company
  title: Kiwilogic on LinkedIn
  type: LinkedIn
  url: https://www.linkedin.com/company/kiwilogic-com
- group: company
  title: Earlybird Venture Capital portfolio profile
  type: Investor
  url: https://earlybird.com/companies/kiwilogic-com-ag
- group: design
  href: https://artifacts.apis.io/kiwilogic/lifecycle/kiwilogic-lifecycle.yml
  title: Company and product lifecycle
  type: Lifecycle
  url: lifecycle/kiwilogic-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/kiwilogic/security/kiwilogic-domain-security.yml
  title: Domain security probe
  type: DomainSecurity
  url: security/kiwilogic-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/kiwilogic/llms/kiwilogic-llms.txt
  title: llms.txt
  type: LLMsTxt
  url: llms/kiwilogic-llms.txt
created: '2026-07-17'
description: Kiwilogic.com AG was a German conversational-AI pioneer founded in 1999 in Hamburg, with a secondary office in London. It built the Lingubot platform, one of the earliest commercial natural-language dialogue engines for the web, which let online businesses deploy interactive virtual characters that acted as store greeter, customer-support agent, product specialist and entertainer across web sites and mobile messaging channels. The company was backed by Earlybird Venture Capital (approximately $5.2M reported) and won a best-German-startup award in 2000. The Lingubot business was acquired in the mid-2000s and folded into Artificial Solutions, whose Teneo conversational-AI and voice-AI platform is the commercial successor; the kiwilogic.com domain now issues a blanket redirect to teneo.ai. Kiwilogic operates no independent developer portal, documentation, or API surface today, and this profile is maintained as a historical company record within the API Evangelist network rather
  than as an active API provider.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/kiwilogic.png
layout: provider
modified: '2026-07-19'
name: Kiwilogic
nav: Providers
network: true
overview: Kiwilogic is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Conversational AI, Chatbots, Natural Language Processing, and Virtual Agents.
random_paper: 2
score:
  band: minimal
  composite: 3.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.48
      facet: regulatory
      mean: 17.9
      score: 1.4
      weight: 0.15
    base: 5.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.07
  coverage:
    artifact_dirs: 6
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
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 3.1
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 1.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kiwilogic/kiwilogic-2026-07-25T223921.png
security:
- kind: domain-security
  name: Kiwilogic Domain Security
  slug: kiwilogic-domain-security
  summary_line: DMARC
slug: kiwilogic
tags:
- Company
- Conversational AI
- Chatbots
- Natural Language Processing
- Virtual Agents
- Customer Service
- Language Technology
- Germany
- Acquired
- Historical
website: http://www.kiwilogic.com/
---
