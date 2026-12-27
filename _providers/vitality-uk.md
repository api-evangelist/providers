---
access_model:
  confidence: low
  gated: partner
  gated_source:
  - tag:Partner Gated
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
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
    error_semantics: derived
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
  score: 15.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Vitality's production API gateway, running WSO2 API Manager at apis.vitality.co.uk (origin wso2-prd-apigw.tvc.vitality.co.uk:8243 behind an AWS load balancer in eu-west-1). The gateway is publicly res
  name: Vitality Partner API Gateway
  slug: vitality-partner-api-gateway
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/vitality-uk/security/vitality-uk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vitality-uk-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.vitality.co.uk/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/VitalityUK
- group: operate
  title: ''
  type: Contact
  url: https://www.vitality.co.uk/contact/
- group: operate
  title: ''
  type: Support
  url: https://www.vitality.co.uk/support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.vitality.co.uk/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.vitality.co.uk/legal/
- group: auth
  href: https://artifacts.apis.io/vitality-uk/authentication/vitality-uk-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vitality-uk-authentication.yml
- group: auth
  href: https://artifacts.apis.io/vitality-uk/scopes/vitality-uk-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/vitality-uk-scopes.yml
- group: other
  href: https://artifacts.apis.io/vitality-uk/well-known/vitality-uk-openid-configuration.json
  title: ''
  type: OpenIDConnect
  url: well-known/vitality-uk-openid-configuration.json
- group: agent
  href: https://artifacts.apis.io/vitality-uk/well-known/vitality-uk-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vitality-uk-well-known.yml
- group: design
  href: https://artifacts.apis.io/vitality-uk/conformance/vitality-uk-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vitality-uk-conformance.yml
- group: design
  href: https://artifacts.apis.io/vitality-uk/errors/vitality-uk-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/vitality-uk-problem-types.yml
- group: design
  href: https://artifacts.apis.io/vitality-uk/conventions/vitality-uk-conventions.yml
  title: ''
  type: Conventions
  url: conventions/vitality-uk-conventions.yml
- group: design
  href: https://artifacts.apis.io/vitality-uk/lifecycle/vitality-uk-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/vitality-uk-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/vitality-uk/llms/vitality-uk-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vitality-uk-llms.txt
- group: commercial
  href: https://artifacts.apis.io/vitality-uk/terms/vitality-uk-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/vitality-uk-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/vitality-uk/privacy/vitality-uk-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/vitality-uk-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/vitality-uk/eligibility/vitality-uk-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/vitality-uk-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/vitality-uk/data-license/vitality-uk-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/vitality-uk-data-license.yml
created: '2026-07-25'
description: 'Vitality is a United Kingdom health and life insurer, operating as VitalityHealth and VitalityLife under the Vitality umbrella brand and owned by the South African financial services group Discovery Limited. Formed from the 2004 PruHealth joint venture with Prudential and the 2010 acquisition of Standard Life Healthcare, and rebranded to Vitality in 2014, it is the UK''s third-largest private medical insurer behind Bupa and AXA, with roughly 1.9 million members and a shared-value model that prices private medical insurance, life cover and protection against member health and activity engagement. Its lines of business are private medical insurance, life insurance and protection, and workplace/employee benefits distributed through intermediaries, employee benefit consultants and bank partnerships rather than direct developer channels. Vitality''s API posture is partner-gated and undocumented in public: it has modernised onto a WSO2 API Manager platform to decouple core policy
  and member services from front-end applications and to shorten partner onboarding, and it runs a publicly resolvable production API gateway at apis.vitality.co.uk, but it publishes no self-serve developer portal, no API reference, no OpenAPI or Swagger definitions and no public quote, bind, issue or FNOL endpoints. Credentials are issued through commercial partner onboarding and the gateway''s OAuth2 client-credentials token endpoint rejects anonymous callers. There is no public ACORD, AL3 or NGDS reference for the UK entity, which is consistent with a life-and-health carrier in a market where ACORD adoption is concentrated in the London subscription market rather than in retail health and protection.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-07-25'
name: Vitality
nav: Providers
network: true
overview: 'Vitality is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Insurance, United Kingdom, Health Insurance, Life Insurance, and Employee Benefits.


  Vitality''s developer surface includes support, authentication, and 18 more developer resources.'
random_paper: 35
scopes:
- name: Vitality Scopes
  scope_count: 5
  slug: vitality-uk-scopes
  summary_line: 5 scopes · authorizationCode/clientCredentials
score:
  band: emerging
  composite: 20.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.59
      facet: regulatory
      mean: 16.6
      score: 27.2
      weight: 0.15
    base: 19.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.94
  coverage:
    artifact_dirs: 15
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 73.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 20.9
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 27.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/vitality-uk/vitality-uk-2026-09-02T170104.png
security:
- kind: authentication
  name: Vitality Authentication
  slug: vitality-uk-authentication
  summary_line: oauth2/openIdConnect · 2 schemes
- kind: domain-security
  name: Vitality Domain Security
  slug: vitality-uk-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: vitality-uk
tags:
- Insurance
- United Kingdom
- Health Insurance
- Life Insurance
- Employee Benefits
- Carrier
- Policy Administration
- Underwriting
website: https://www.vitality.co.uk/
---
