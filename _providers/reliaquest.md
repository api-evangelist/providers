---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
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
    cli: three_quarters
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 10.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: The GreyMatter API exposes select GreyMatter capabilities through a single GraphQL endpoint. All requests are HTTPS POSTs with JSON bodies authenticated by an X-API-KEY header; 58 queries and 95 mutat
  name: GreyMatter API
  slug: greymatter-api
- description: REST API of the Digital Shadows SearchLight digital-risk-protection portal, operated by ReliaQuest since its 2022 acquisition of Digital Shadows (unauthenticated calls return a JSON error that names d
  name: Digital Shadows SearchLight Portal API
  slug: searchlight-portal-api
artifact_total: 13
collections:
- collection_type: postman
  name: GreyMatter API
  slug: postman-reliaquest-greymatter-api
common:
- group: auth
  href: https://artifacts.apis.io/reliaquest/security/reliaquest-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/reliaquest-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://reliaquest.com/
- group: company
  title: ''
  type: Blog
  url: https://reliaquest.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://reliaquest.com/rss.xml
- group: docs
  title: ''
  type: Documentation
  url: https://apidocs.myreliaquest.com/
- group: docs
  title: ''
  type: APIReference
  url: https://apidocs.myreliaquest.com/
- group: build
  title: ''
  type: Postman
  url: https://apidocs.myreliaquest.com/
- group: build
  title: ''
  type: Integrations
  url: https://reliaquest.com/integrations/
- group: operate
  title: ''
  type: ChangeLog
  url: https://reliaquest.com/product-release/
- group: operate
  href: https://artifacts.apis.io/reliaquest/changelog/reliaquest-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/reliaquest-changelog.yml
- group: operate
  title: ''
  type: FAQ
  url: https://reliaquest.com/resources/greymatter-faq/
- group: commercial
  title: ''
  type: Pricing
  url: https://reliaquest.com/resources/greymatter-faq/pricing-and-return-on-investment-faq/
- group: commercial
  href: https://artifacts.apis.io/reliaquest/plans/reliaquest-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/reliaquest-plans-pricing.yml
- group: commercial
  title: ''
  type: ServiceLevelAgreement
  url: https://reliaquest.com/greymatter-service-level/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://reliaquest.com/greymatter-psa/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://reliaquest.com/privacy-policy/
- group: operate
  title: ''
  type: Support
  url: https://reliaquest.com/contact-us/
- group: company
  title: ''
  type: About
  url: https://reliaquest.com/about-us/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/reliaquest
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/reliaquest/
- group: agent
  title: ''
  type: LLMsTxt
  url: https://reliaquest.com/llms.txt
- group: agent
  href: https://artifacts.apis.io/reliaquest/llms/reliaquest-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/reliaquest-llms.txt
- group: auth
  title: ''
  type: VulnerabilityDisclosure
  url: https://reliaquest.com/report-potential-security-vulnerability/
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://bugcrowd.com/engagements/reliaquest-vdpesf
- group: build
  href: https://artifacts.apis.io/reliaquest/packages/reliaquest-packages.yml
  title: ''
  type: Packages
  url: packages/reliaquest-packages.yml
- group: build
  href: https://artifacts.apis.io/reliaquest/cli/reliaquest-cli.yml
  title: ''
  type: CLI
  url: cli/reliaquest-cli.yml
- group: design
  href: https://artifacts.apis.io/reliaquest/conformance/reliaquest-conformance.yml
  title: ''
  type: Conformance
  url: conformance/reliaquest-conformance.yml
- group: auth
  href: https://artifacts.apis.io/reliaquest/conformance/reliaquest-conformance.yml
  title: ''
  type: Compliance
  url: conformance/reliaquest-conformance.yml
- group: design
  href: https://artifacts.apis.io/reliaquest/lifecycle/reliaquest-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/reliaquest-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/reliaquest/rate-limits/reliaquest-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/reliaquest-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/reliaquest/conventions/reliaquest-conventions.yml
  title: ''
  type: Conventions
  url: conventions/reliaquest-conventions.yml
- group: agent
  href: https://artifacts.apis.io/reliaquest/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/reliaquest/terms/reliaquest-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/reliaquest-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/reliaquest/privacy/reliaquest-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/reliaquest-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/reliaquest/compliance/reliaquest-compliance.yml
  title: ''
  type: Attestations
  url: compliance/reliaquest-compliance.yml
- group: other
  href: https://artifacts.apis.io/reliaquest/eligibility/reliaquest-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/reliaquest-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/reliaquest/data-license/reliaquest-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/reliaquest-data-license.yml
created: '2026-09-18'
description: ReliaQuest is a Tampa-based, privately held cybersecurity company whose GreyMatter platform runs agentic AI security operations (detection, containment, investigation and response) on top of the security tools a customer already owns, connected through bidirectional APIs to 300+ technologies. Customers automate GreyMatter through the GreyMatter API, a single-endpoint GraphQL API (incidents, cases, tasks, detections, playbooks, DRP alerts, discover tasks, users, access groups and API keys) documented as a public Postman collection at apidocs.myreliaquest.com and authenticated with an X-API-KEY header. ReliaQuest also operates the Digital Shadows SearchLight Portal API (digital risk protection) acquired with Digital Shadows in 2022, whose reference is customer-only.
image: https://resources.reliaquest.com/image/upload/c_limit,w_1024,h_1024,f_webp,q_auto/v1725562607/reliaquest-author-logo.jpg
layout: provider
mcp_servers:
- description: ''
  name: ReliaQuest MCP Server
  slug: reliaquest-mcp-yml
modified: '2026-09-18'
name: ReliaQuest
nav: Providers
network: true
overview: 'ReliaQuest is listed with 2 APIs on the [APIs.io](https://apis.io/) network, including GreyMatter API, and 1 more. Tagged areas include Cybersecurity, Security Operations, Threat Detection, Incident Response, and Threat Intelligence.


  ReliaQuest''s developer surface includes engineering blog, documentation, API reference, changelog, FAQ, pricing, support, and 30 more developer resources.'
plans:
- name: ReliaQuest Plans Pricing
  plan_count: 0
  slug: reliaquest-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 0
  name: ReliaQuest Rate Limits
  slug: reliaquest-rate-limits
score:
  band: developing
  composite: 40.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    base: 37.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.78
  coverage:
    artifact_dirs: 28
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 18.2
    contract_quality: 7.8
    developer_ergonomics: 50.6
    discoverability: 73.2
    operational_transparency: 47.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 40.8
  provenance:
    conformance: first-party
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/reliaquest/reliaquest-2026-10-11T125115.png
security:
- kind: authentication
  name: ReliaQuest Authentication
  slug: reliaquest-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: ReliaQuest Domain Security
  slug: reliaquest-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: ReliaQuest Vulnerability Disclosure
  slug: reliaquest-vulnerability-disclosure
  summary_line: Bugcrowd · contact published
- kind: trust-center
  name: ReliaQuest Trust Center
  slug: reliaquest-trust-center
  summary_line: SOC 2 Type II, HIPAA, PCI DSS
skill_count: 3
skills:
- name: Run a response playbook and monitor the run
  slug: reliaquest-run-a-response-playbook
  url: https://artifacts.apis.io/reliaquest/skills/reliaquest-run-a-response-playbook.md
- name: Triage and close a GreyMatter incident
  slug: reliaquest-triage-and-close-an-incident
  url: https://artifacts.apis.io/reliaquest/skills/reliaquest-triage-and-close-an-incident.md
- name: Work digital-risk-protection alerts
  slug: reliaquest-work-drp-alerts
  url: https://artifacts.apis.io/reliaquest/skills/reliaquest-work-drp-alerts.md
slug: reliaquest
tags:
- Cybersecurity
- Security Operations
- Threat Detection
- Incident Response
- Threat Intelligence
- Digital Risk Protection
- AI Agents
- GraphQL
website: https://reliaquest.com/
---
