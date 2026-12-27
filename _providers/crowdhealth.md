---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - rate-limits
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
    mcp_server: verified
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 10.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 5
common:
- group: auth
  href: https://artifacts.apis.io/crowdhealth/security/crowdhealth-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/crowdhealth-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.joincrowdhealth.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.joincrowdhealth.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.joincrowdhealth.com/registration/new
- group: start
  title: ''
  type: Login
  url: https://app.joincrowdhealth.com/users/sign_in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.joincrowdhealth.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.joincrowdhealth.com/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://www.joincrowdhealth.com/resources/blog
- group: operate
  title: ''
  type: Support
  url: https://www.joincrowdhealth.com/contact
- group: operate
  title: ''
  type: FAQ
  url: https://www.joincrowdhealth.com/resources/faq
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/JoinCrowdHealth
- group: auth
  title: ''
  type: Security
  url: https://www.joincrowdhealth.com/data-security
- group: auth
  title: ''
  type: Compliance
  url: https://www.joincrowdhealth.com/data-security
- group: commercial
  href: https://artifacts.apis.io/crowdhealth/plans/crowdhealth-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/crowdhealth-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/crowdhealth/rate-limits/crowdhealth-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/crowdhealth-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/crowdhealth/conformance/crowdhealth-conformance.yml
  title: ''
  type: Conformance
  url: conformance/crowdhealth-conformance.yml
- group: auth
  href: https://artifacts.apis.io/crowdhealth/security/crowdhealth-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/crowdhealth-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/crowdhealth/llms/crowdhealth-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/crowdhealth-llms.txt
- group: commercial
  href: https://artifacts.apis.io/crowdhealth/terms/crowdhealth-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/crowdhealth-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/crowdhealth/privacy/crowdhealth-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/crowdhealth-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/crowdhealth/compliance/crowdhealth-compliance.yml
  title: ''
  type: Attestations
  url: compliance/crowdhealth-compliance.yml
- group: other
  href: https://artifacts.apis.io/crowdhealth/eligibility/crowdhealth-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/crowdhealth-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/crowdhealth/ai-preferences/crowdhealth-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/crowdhealth-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/crowdhealth/data-license/crowdhealth-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/crowdhealth-data-license.yml
coverage:
  checked: '2026-08-12'
  detail: CrowdHealth is a consumer health-crowdfunding app with no developer program at all — its only API is a private Apollo GraphQL endpoint at api.joincrowdhealth.com/graphql that backs its own web and mobile apps, and that endpoint answers introspection with INTROSPECTION_DISABLED, so no contract exists to read even for its own clients.
  evidence:
  - status: 400
    url: https://api.joincrowdhealth.com/graphql
  - status: 404
    url: https://api.joincrowdhealth.com/openapi.json
  - status: 404
    url: https://www.joincrowdhealth.com/.well-known/agent-card.json
  - status: 404
    url: https://www.joincrowdhealth.com/llms.txt
  reason: no-developer-program
  state: none
created: '2026-08-11'
description: 'CrowdHealth is an Austin, Texas company offering community-powered health care crowdfunding as an alternative to traditional health insurance. Members pay a monthly membership (advocacy) fee and commit a monthly contribution amount that is used to fund other members'' eligible medical bills peer-to-peer, without premiums, networks, or claim denials. The platform bundles bill negotiation, personal care advocates, provider search, prescription discounts and care navigation into a consumer web app and iOS/Android mobile apps. CrowdHealth is a consumer product company: it operates a private Apollo GraphQL backend at api.joincrowdhealth.com that serves its own apps, but publishes no public API, SDK, developer portal, or machine-readable contract of any kind.'
image: https://cdn.prod.website-files.com/60db2ced4a27795173580197/65bba6a83a452a08f68cd220_Open%20Graph%20Image%20V2.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.joincrowdhealth.com over HTTP.
  name: CrowdHealth MCP Server
  slug: crowdhealth
modified: '2026-08-12'
name: CrowdHealth
nav: Providers
network: true
overview: 'CrowdHealth is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Healthcare, Health Insurance, and Health Sharing.


  CrowdHealth''s developer surface includes pricing, signup flow, engineering blog, support, FAQ, and 19 more developer resources.'
plans:
- name: CrowdHealth Plans Pricing
  plan_count: 1
  slug: crowdhealth-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 0
  name: CrowdHealth Rate Limits
  slug: crowdhealth-rate-limits
score:
  band: thin
  composite: 28.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.95
      facet: regulatory
      mean: 12.1
      score: 25.1
      weight: 0.15
    base: 26.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.3
  coverage:
    artifact_dirs: 17
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 51.7
    operational_transparency: 14.3
  previous_composite: 28.3
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 25.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/crowdhealth/crowdhealth-2026-09-02T145202.png
security:
- kind: domain-security
  name: CrowdHealth Domain Security
  slug: crowdhealth-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: CrowdHealth Vulnerability Disclosure
  slug: crowdhealth-vulnerability-disclosure
  summary_line: Hackerone
slug: crowdhealth
tags:
- Company
- Health
- Healthcare
- Health Insurance
- Health Sharing
- Crowdfunding
- Medical Billing
- Consumer Health
- Insurance Alternative
- Fintech
website: https://www.joincrowdhealth.com/
---
