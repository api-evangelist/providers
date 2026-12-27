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
artifact_total: 2
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.omc.com/feed/
- group: company
  title: ''
  type: Website
  url: https://www.omc.com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/omnicom
- group: company
  title: ''
  type: Newsroom
  url: https://www.omc.com/news/
- group: company
  title: ''
  type: Investor Relations
  url: https://investor.omc.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.omc.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.omc.com/privacy-notice/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/annalect
- group: auth
  href: https://artifacts.apis.io/omnicom/security/omnicom-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/omnicom-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/omnicom/llms/omnicom-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/omnicom-llms.txt
- group: commercial
  href: https://artifacts.apis.io/omnicom/terms/omnicom-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/omnicom-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/omnicom/privacy/omnicom-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/omnicom-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/omnicom/eligibility/omnicom-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/omnicom-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/omnicom/ai-preferences/omnicom-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/omnicom-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/omnicom/data-license/omnicom-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/omnicom-data-license.yml
coverage:
  checked: '2026-08-12'
  detail: Omnicom markets the Omni platform heavily but ships it only as an agency/client application at omni.omc.com — an Angular SPA that 301s every unknown path to /home/ and then answers 200 with the same HTML shell — and publishes no developer portal, API reference, spec or SDK anywhere; api., developer. and docs.omc.com do not resolve in DNS.
  evidence:
  - status: 404
    url: https://www.omc.com/openapi.json
  - status: 404
    url: https://www.omc.com/.well-known/agent-card.json
  - status: 301
    url: https://omni.omc.com/openapi.json
  - status: 404
    url: https://www.omc.com/llms.txt
  - status: 403
    url: https://www.omc.com/wp-json/
  reason: no-developer-program
  state: none
created: '2026-03-21'
description: 'Omnicom Group Inc. (NYSE: OMC) is the world''s largest marketing and sales communications holding company, formed in its current shape when Omnicom completed its acquisition of Interpublic Group on 26 November 2025, combining pro forma revenue in excess of $25 billion. The company operates across advertising, media, precision marketing, commerce, public relations, healthcare, branding, experiential and production, serving clients in more than 100 countries through agency networks including BBDO, DDB, TBWA, OMD, PHD, Hearts & Science, McCann, FCB, Mediabrands, Flywheel and Acxiom. Its Omni platform — built and operated by Annalect, Omnicom''s data, technology and AI division — is marketed as an AI-driven marketing intelligence operating system spanning orchestration, production, predictive intelligence and outcome-driven activation, and is grounded in Acxiom Real ID identity data. As of the 2026-08-12 probe, Omnicom publishes no public developer program: no developer portal,
  API reference, OpenAPI/AsyncAPI/GraphQL document, SDK, MCP server or A2A agent card is served from any Omnicom host. The corporate site moved from omnicomgroup.com to omc.com, which 301-redirects the legacy domain.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/omnicom.png
layout: provider
modified: '2026-10-06'
name: Omnicom Group
nav: Providers
network: true
overview: Omnicom Group is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Fortune 500, Advertising, Marketing, Holding Company, and Media.
random_paper: 34
score:
  band: emerging
  composite: 12.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 15.1
      score: 11.9
      weight: 0.15
    base: 12.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.23
  coverage:
    artifact_dirs: 12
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
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 4.8
  previous_composite: 12.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/omnicom/omnicom-2026-06-20T190706.png
security:
- kind: domain-security
  name: Omnicom Group Domain Security
  slug: omnicom-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Omnicom Group Vulnerability Disclosure
  slug: omnicom-vulnerability-disclosure
  summary_line: Hackerone
slug: omnicom
tags:
- Fortune 500
- Advertising
- Marketing
- Holding Company
- Media
- Public Relations
- Marketing Technology
- Commerce
- Data & Analytics
website: https://www.omc.com
---
