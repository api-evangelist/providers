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
  href: https://artifacts.apis.io/lablabee/security/lablabee-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lablabee-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lablabee.com
- group: company
  title: ''
  type: Blog
  url: https://www.lablabee.com/blog
- group: start
  title: ''
  type: SignUp
  url: https://www.lablabee.com/start-free-trial
- group: start
  title: ''
  type: Login
  url: https://app.lablabee.com/
- group: operate
  title: ''
  type: Support
  url: https://www.lablabee.com/contact-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.lablabee.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.lablabee.com/privacy-policy
- group: company
  title: ''
  type: About
  url: https://www.lablabee.com/about/company
- group: company
  title: ''
  type: Partners
  url: https://www.lablabee.com/about/partners
- group: other
  title: ''
  type: Catalog
  url: https://www.lablabee.com/catalog
- group: other
  title: ''
  type: WhitePapers
  url: https://www.lablabee.com/ebooks
- group: agent
  href: https://artifacts.apis.io/lablabee/llms/lablabee-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lablabee-llms.txt
- group: commercial
  href: https://artifacts.apis.io/lablabee/terms/lablabee-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/lablabee-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/lablabee/eligibility/lablabee-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/lablabee-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/lablabee/ai-preferences/lablabee-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/lablabee-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/lablabee/data-license/lablabee-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/lablabee-data-license.yml
created: '2026-07-17'
description: 'LabLabee is an AI-powered enablement, testing and troubleshooting platform for telecom teams, positioning itself as "the Copilot for Telco Engineers." The platform delivers on-demand, hands-on labs, sandboxes, learning paths and skill tests covering 4G/5G and Open RAN, IMS, network OAM, SDN and IP networking, telco cloud (OpenStack, OpenShift, Kubernetes, Docker), DevOps and GitOps automation (Terraform, Ansible, CI/CD), Linux, IAM and cybersecurity, and Industry 4.0 and IoT. Three AI capabilities sit on top of the lab catalog: AI Ask (search across telecom standards, vendor documentation and enterprise knowledge), AI Test (automated test execution and configuration validation) and AI Troubleshoot (automated trace analysis and root-cause identification). LabLabee serves telcos, universities, system integrators, network vendors and industrial private-network operators. Founded by Samir Tahraoui (CEO) and Mahfoud S. A. Mebarek (CPO), the company is backed by Accel, Kima Ventures,
  Reach Capital, Brighteye Ventures and 500 Global, and has been recognized as Best Telecom Startup by the World Communication Awards and with the TM Forum Growth Challenge Award. As of this enrichment pass LabLabee publishes no public developer program - no API documentation, API reference, OpenAPI, SDKs, CLI or public package artifacts were found on any of its surfaces.'
image: https://cdn.prod.website-files.com/613b2003a2724c27229f09b4/68bf95124ace4d2736f20b05_Horizantal%20Logo%20Green%20White.svg
layout: provider
modified: '2026-07-19'
name: LabLabee
nav: Providers
network: true
overview: 'LabLabee is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Telecommunications, Network Automation, Training, and Education.


  LabLabee''s developer surface includes engineering blog, signup flow, support, and 14 more developer resources.'
random_paper: 8
score:
  band: emerging
  composite: 12.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.89
      facet: regulatory
      mean: 20.4
      score: 7.8
      weight: 0.15
    base: 14.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.71
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 12.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lablabee/lablabee-2026-07-25T224419.png
security:
- kind: domain-security
  name: LabLabee Domain Security
  slug: lablabee-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: lablabee
tags:
- Company
- Telecommunications
- Network Automation
- Training
- Education
- Artificial Intelligence
- Cloud-Native
- 5G
- Open RAN
- Kubernetes
- DevOps
- Sandbox
website: https://lablabee.com
---
