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
  href: https://artifacts.apis.io/plant-an-app/security/plant-an-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/plant-an-app-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/plant-an-app/llms/plant-an-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/plant-an-app-llms.txt
- group: company
  title: ''
  type: Website
  url: https://plantanapp.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://learn.plantanapp.com/docs/current/general/welcome
- group: docs
  title: ''
  type: Documentation
  url: https://learn.plantanapp.com/docs/current/general/welcome
- group: start
  title: ''
  type: GettingStarted
  url: https://learn.plantanapp.com/docs/current/general/getting-started
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/plantanapp
- group: company
  title: ''
  type: Blog
  url: https://www.plantanapp.com/blog
- group: operate
  title: ''
  type: Support
  url: https://console.plantanapp.com/support
- group: operate
  title: ''
  type: HelpCenter
  url: https://community.plantanapp.com
- group: start
  title: ''
  type: Login
  url: https://console.plantanapp.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.plantanapp.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.plantanapp.com/privacy
- group: commercial
  href: https://artifacts.apis.io/plant-an-app/terms/plant-an-app-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/plant-an-app-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/plant-an-app/privacy/plant-an-app-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/plant-an-app-privacy-policy.yml
- group: docs
  href: https://artifacts.apis.io/plant-an-app/ai-preferences/plant-an-app-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/plant-an-app-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/plant-an-app/data-license/plant-an-app-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/plant-an-app-data-license.yml
created: '2026-07-17'
description: Plant an App is a developer-first low-code application development platform used to build case management systems, citizen service portals, workflow automation, compliance dashboards, and legacy-system integrations. It is positioned for government agencies, federal missions, and contractors, is hosted on Amazon Web Services, and offers a documentation portal, academy, and community for app builders. It is a low-code builder platform rather than a public REST API product; no public OpenAPI specification or API reference is published. Backed by 500 Global.
image: https://avatars.githubusercontent.com/u/7024944?v=4
layout: provider
modified: '2026-07-20'
name: Plant an App
nav: Providers
network: true
overview: 'Plant an App is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Low-Code, No-Code, Application Development, and Workflow Automation.


  Plant an App''s developer surface includes documentation, getting-started guide, engineering blog, support, and 13 more developer resources.'
random_paper: 1
score:
  band: emerging
  composite: 21.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.56
      facet: regulatory
      mean: 13.3
      score: 9.6
      weight: 0.15
    base: 21.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.13
  coverage:
    artifact_dirs: 11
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
    developer_ergonomics: 37.2
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 21.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/plant-an-app/plant-an-app-2026-09-02T151422.png
security:
- kind: domain-security
  name: Plant an App Domain Security
  slug: plant-an-app-domain-security
  summary_line: TLSv1.3 · DMARC
slug: plant-an-app
tags:
- Company
- Low-Code
- No-Code
- Application Development
- Workflow Automation
- Case Management
- Government
- Platform
website: https://plantanapp.com
---
