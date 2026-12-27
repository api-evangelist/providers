---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: http://<robot-ip>:9090/v1
  baseurl_source: declared
  description: Receive data from remote device.
  name: UBTech Subscriptions API
  slug: ubtech-subscriptions-api
artifact_total: 8
asyncapis:
- description: ''
  name: Ubtech Yanshee Subscriptions Webhooks
  slug: ubtech-yanshee-subscriptions-webhooks
collections:
- collection_type: open
  name: Yanshee Open ADK subscriptions API
  slug: open-ubtech-subscriptions-api
common:
- group: company
  title: ''
  type: Website
  url: https://ubtrobot.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://yandev.ubtrobot.com/
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/UBTEDU/Yan_ADK/tree/master/docs
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/UBTEDU
- group: company
  title: ''
  type: Blog
  url: https://www.ubtrobot.com/en/about/news
- group: operate
  title: ''
  type: Support
  url: https://www.ubtrobot.com/en/support/downloads
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ubtrobot.com/en/privacy/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ubtrobot.com/en/privacy/term-of-use
- group: auth
  title: ''
  type: Security
  url: https://www.ubtrobot.com/en/privacy/loophole/
- group: auth
  href: https://artifacts.apis.io/ubtech/security/ubtech-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ubtech-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ubtech/security/ubtech-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ubtech-domain-security.yml
- group: build
  href: https://artifacts.apis.io/ubtech/packages/ubtech-packages.yml
  title: ''
  type: Packages
  url: packages/ubtech-packages.yml
- group: build
  href: https://artifacts.apis.io/ubtech/packages/ubtech-packages.yml
  title: ''
  type: SDKs
  url: packages/ubtech-packages.yml
- group: agent
  href: https://artifacts.apis.io/ubtech/mcp/ubtech-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/ubtech-mcp.yml
- group: agent
  href: https://artifacts.apis.io/ubtech/llms/ubtech-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ubtech-llms.txt
- group: other
  href: https://artifacts.apis.io/ubtech/overlays/ubtech-yanshee-openadk-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ubtech-yanshee-openadk-overlay.yaml
- group: design
  href: https://artifacts.apis.io/ubtech/conformance/ubtech-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ubtech-conformance.yml
- group: design
  href: https://artifacts.apis.io/ubtech/lifecycle/ubtech-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ubtech-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/ubtech/changelog/ubtech-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/ubtech-changelog.yml
- group: design
  href: https://artifacts.apis.io/ubtech/conventions/ubtech-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ubtech-conventions.yml
- group: auth
  href: https://artifacts.apis.io/ubtech/authentication/ubtech-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ubtech-authentication.yml
- group: design
  href: https://artifacts.apis.io/ubtech/asyncapi/ubtech-yanshee-subscriptions-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/ubtech-yanshee-subscriptions-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/ubtech/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/ubtech/terms/ubtech-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ubtech-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ubtech/privacy/ubtech-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ubtech-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ubtech/eligibility/ubtech-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ubtech-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/ubtech/ai-preferences/ubtech-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/ubtech-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/ubtech/data-license/ubtech-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ubtech-data-license.yml
created: '2026-07-17'
description: UBTech Robotics is a Shenzhen-based robotics company building humanoid robots (the Walker series), commercial service robots (Cruzr, CADEBOT), AI education robots and kits (Yanshee, uKit, UGOT, Jimu), and consumer smart hardware (Alpha robots, AIRROBO). Its developer surface centers on the Yanshee educational humanoid, an open Raspberry Pi-based robot that exposes a device-local REST API (Yanshee Open ADK, Swagger 2.0) with an on-robot Swagger UI, a push-based subscription event surface, and Python, C, and Arduino SDKs published through the UBTEDU GitHub organization.
image: https://avatars.githubusercontent.com/u/32864785?v=4
layout: provider
modified: '2026-07-21'
name: UBTech
nav: Providers
network: true
overview: 'UBTech publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Subscriptions API. Tagged areas include Company, Robotics, Humanoid Robots, Education Technology, and Artificial Intelligence.


  The UBTech catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  UBTech''s developer surface includes documentation, engineering blog, support, changelog, authentication, and 23 more developer resources.'
random_paper: 35
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: UBTech API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: ubtech-rules
score:
  band: developing
  composite: 45.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.56
      facet: regulatory
      mean: 18.4
      score: 28.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.24
  coverage:
    artifact_dirs: 30
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 18.2
    contract_quality: 46.7
    developer_ergonomics: 64.5
    discoverability: 66.1
    operational_transparency: 35.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 45.2
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 28.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ubtech/ubtech-2026-09-02T164832.png
security:
- kind: authentication
  name: UBTech Authentication
  slug: ubtech-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: UBTech Domain Security
  slug: ubtech-domain-security
  summary_line: TLSv1.2 · DMARC
- kind: vulnerability-disclosure
  name: UBTech Vulnerability Disclosure
  slug: ubtech-vulnerability-disclosure
  summary_line: Hackerone
skill_count: 1
skills:
- name: Receive Yanshee robot events
  slug: ubtech-receive-yanshee-events
  url: https://artifacts.apis.io/ubtech/skills/ubtech-receive-yanshee-events.md
slug: ubtech
tags:
- Company
- Robotics
- Humanoid Robots
- Education Technology
- Artificial Intelligence
- Consumer Electronics
- Service Robots
website: https://ubtrobot.com
---
