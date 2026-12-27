---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Certman is a cloud-based certificate authority management platform. This API allows you to manage Certificate Authorities and issue, renew, and revoke certificates programmatically.
  name: Certman API
  slug: certman-api
artifact_total: 5
common:
- group: auth
  title: ''
  type: Security
  url: https://certman.app/en/security
- group: commercial
  href: https://artifacts.apis.io/certman-app/plans/certman-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/certman-app-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/certman-app/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/certman-app/conformance/certman-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/certman-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/certman-app/llms/certman-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/certman-app-llms.txt
- group: auth
  href: https://artifacts.apis.io/certman-app/well-known/certman-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/certman-app-security.txt
- group: agent
  href: https://artifacts.apis.io/certman-app/well-known/certman-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/certman-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/certman-app/hosts/certman-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/certman-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/certman-app/vendors/certman-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/certman-app-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://certman.app/en/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://certman.app/en/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://certman.app/en/pricing
- group: start
  title: ''
  type: Login
  url: https://certman.app/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/certman
- group: docs
  title: ''
  type: Documentation
  url: https://certman.app/en/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://certman.app/en/docs/getting-started
- group: auth
  href: https://artifacts.apis.io/certman-app/security/certman-app-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/certman-app-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/certman-app/security/certman-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/certman-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://certman.app/
- group: commercial
  href: https://artifacts.apis.io/certman-app/terms/certman-app-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/certman-app-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/certman-app/privacy/certman-app-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/certman-app-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/certman-app/eligibility/certman-app-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/certman-app-eligibility.yml
created: '2026-11-03'
description: Certman provides a scalable Certificate Authority platform that automates PKI management for developers and enterprises. It enables creation of root CAs, issuance of unlimited TLS certificates, and integration via API to streamline internal certificate workflows across home labs, DevOps pipelines, and large-scale production environments.
image: https://certman.app/og-image.png
layout: provider
modified: '2026-11-03'
name: Certman
nav: Providers
network: true
overview: 'Certman is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Certificate Authority, PKI, TLS, and Automation.


  Certman''s developer surface includes pricing, documentation, getting-started guide, and 19 more developer resources.'
plans:
- name: Certman Plans Pricing
  plan_count: 3
  slug: certman-app-plans-pricing
random_paper: 32
score:
  band: thin
  composite: 30.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    base: 27.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.03
  coverage:
    artifact_dirs: 18
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 22.7
    discoverability: 75.0
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.0
  provenance:
    conformance: derived
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/certman-app/certman-app-2026-12-08T195741.png
security:
- kind: domain-security
  name: Certman Domain Security
  slug: certman-app-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: Certman Vulnerability Disclosure
  slug: certman-app-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: whoami
  slug: certman-app-whoami-skill
  url: https://artifacts.apis.io/certman-app/skills/certman-app-whoami-skill.md
slug: certman-app
tags:
- Certificate Authority
- PKI
- TLS
- Automation
website: https://certman.app/
---
