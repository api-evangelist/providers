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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'API for Decoda''s AI-native EMR and practice-management platform, linked from the decodahealth.com Developers menu as "API docs & integrations". The API reference at docs.decodahealth.com redirects to '
  name: Decoda Health API
  slug: decoda-health-api
artifact_total: 6
common:
- group: build
  href: https://artifacts.apis.io/decoda-health/integrations/decoda-health-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/decoda-health-integration-edges.yml
- group: auth
  title: ''
  type: Compliance
  url: https://decodahealth.com/security
- group: design
  href: https://artifacts.apis.io/decoda-health/lifecycle/decoda-health-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/decoda-health-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/decoda-health/well-known/decoda-health-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/decoda-health-security.txt
- group: agent
  href: https://artifacts.apis.io/decoda-health/well-known/decoda-health-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/decoda-health-well-known.yml
- group: other
  href: https://artifacts.apis.io/decoda-health/hosts/decoda-health-hosts.yml
  title: ''
  type: Hosts
  url: hosts/decoda-health-hosts.yml
- group: other
  href: https://artifacts.apis.io/decoda-health/vendors/decoda-health-vendors.yml
  title: ''
  type: Vendors
  url: vendors/decoda-health-vendors.yml
- group: auth
  href: https://artifacts.apis.io/decoda-health/security/decoda-health-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/decoda-health-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/decoda-health/security/decoda-health-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/decoda-health-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/decoda-health/security/decoda-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/decoda-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://decodahealth.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.decodahealth.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.decodahealth.com/api-reference/introduction
- group: start
  title: ''
  type: Login
  url: https://app.decodahealth.com
- group: operate
  title: ''
  type: StatusPage
  url: https://status.decodahealth.com/
- group: company
  title: ''
  type: Blog
  url: https://decodahealth.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/decoda-health
- group: auth
  title: ''
  type: Security
  url: https://decodahealth.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://decodahealth.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://decodahealth.com/terms-conditions
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/decoda-health/
- group: company
  title: ''
  type: Careers
  url: https://jobs.ashbyhq.com/decodahealth
coverage:
  checked: '2026-12-15'
  detail: Decoda's API reference at docs.decodahealth.com 307-redirects every path (including /openapi.json and /llms.txt) to a sign-in, landing on an SSO page on app.decodahealth.com, so the contract is visible only to logged-in customers.
  evidence:
  - status: 307
    url: https://docs.decodahealth.com/openapi.json
  - status: 307
    url: https://docs.decodahealth.com/llms.txt
  - status: 307
    url: https://docs.decodahealth.com/api-reference/introduction
  reason: customer-only-docs
  state: gated
created: '2026-12-15'
description: Decoda Health (branded Decoda) builds an AI-native electronic medical record and practice-management operating system for medical spas, wellness and weight-loss clinics and other elective-care practices, covering scheduling, patient records, clinical notes and AI scribe, billing, memberships and packages, inventory, labs, medications, telephony and an AI front desk. Founded in 2023 in Toronto and backed by Y Combinator, it links API docs and integrations from its site at docs.decodahealth.com, which sit behind an SSO login on app.decodahealth.com.
image: https://decodahealth.com/og-image.jpg
layout: provider
modified: '2026-12-15'
name: Decoda Health
nav: Providers
network: true
overview: 'Decoda Health is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Electronic Health Records, Practice Management, and Medical Spas.


  Decoda Health''s developer surface includes documentation, API reference, engineering blog, and 19 more developer resources.'
plans:
- name: Decoda Health Plans Pricing
  plan_count: 0
  slug: decoda-health-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 0
  name: Decoda Health Rate Limits
  slug: decoda-health-rate-limits
score:
  band: emerging
  composite: 24.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.77
      facet: regulatory
      mean: 12.1
      score: 23.9
      weight: 0.15
    base: 22.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.08
  coverage:
    artifact_dirs: 12
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 3.9
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 67.9
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 23.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Decoda Health Domain Security
  slug: decoda-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Decoda Health Vulnerability Disclosure
  slug: decoda-health-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Decoda Health Trust Center
  slug: decoda-health-trust-center
  summary_line: HIPAA
slug: decoda-health
tags:
- Company
- Healthcare
- Electronic Health Records
- Practice Management
- Medical Spas
- Elective Care
- Artificial Intelligence
- Y Combinator
website: https://decodahealth.com/
---
