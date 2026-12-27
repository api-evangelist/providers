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
- group: company
  title: ''
  type: Website
  url: https://www.myactionable.com/
- group: company
  title: ''
  type: LegacyWebsite
  url: https://www.countable.com/
- group: company
  title: ''
  type: About
  url: https://www.myactionable.com/about
- group: operate
  title: ''
  type: Support
  url: https://www.myactionable.com/contact
- group: operate
  title: ''
  type: FAQ
  url: https://www.myactionable.com/faq
- group: start
  title: ''
  type: Login
  url: https://www.myactionable.com/sessions/new
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.myactionable.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.myactionable.com/legal/privacy
- group: commercial
  title: ''
  type: DataProcessingAgreement
  url: https://www.myactionable.com/legal/dpa
- group: commercial
  title: ''
  type: SubscriptionAgreement
  url: https://www.myactionable.com/legal/csa
- group: agent
  href: https://artifacts.apis.io/countable/llms/countable-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/countable-llms.txt
- group: auth
  href: https://artifacts.apis.io/countable/security/countable-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/countable-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/countable/terms/countable-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/countable-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/countable/privacy/countable-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/countable-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/countable/eligibility/countable-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/countable-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/countable/data-license/countable-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/countable-data-license.yml
created: '2026-07-17'
description: 'Countable was a civic-engagement technology company backed by Canaan Partners (seed, partner Joydeep Bhattacharyya) that built a digital platform helping citizens understand what Congress was doing in Washington and contact their elected representatives directly, later extending the same advocacy tooling to organizations and brands. As of this enrichment pass the Countable brand is no longer operating independently: both countable.com and countable.us HTTP 302 to https://www.myactionable.com/, the home of Actionable, a self-service advocacy campaign platform made by CSAG that offers petitions, pledges, lawmaker-message campaigns, supporter video collection, lead capture, polling and in-platform real-time campaign reporting on a $29.99/month self-service plan. No public developer portal, API documentation, OpenAPI definition, SDK, package, webhook catalog, MCP server or /.well-known discovery surface was found on either the legacy Countable hosts or the successor Actionable
  host during this pass.'
image: https://www.myactionable.com/assets/home-page/og-1ca4d6851a13cbfae0adbcc439b63fe44d3d78e763519a000153f50269117fe3.webp
layout: provider
modified: '2026-07-20'
name: Countable
nav: Providers
network: true
overview: 'Countable is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Civic Technology, Government, Advocacy, and Political Engagement.


  Countable''s developer surface includes support, FAQ, and 14 more developer resources.'
random_paper: 37
score:
  band: emerging
  composite: 13.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.72
      facet: regulatory
      mean: 13.3
      score: 8.5
      weight: 0.15
    base: 14.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.84
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 13.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/countable/countable-2026-07-25T210505.png
security:
- kind: domain-security
  name: Countable Domain Security
  slug: countable-domain-security
  summary_line: TLSv1.3 · HSTS
slug: countable
tags:
- Company
- Civic Technology
- Government
- Advocacy
- Political Engagement
- Non-Profit
- Software-as-a-Service
website: https://www.myactionable.com/
---
