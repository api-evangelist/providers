---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 23
  human_in_the_loop: 0
  name: Sertifier Agentic Access
  operation_count: 37
  slug: sertifier-agentic-access
  summary_line: 37 operations · 23 acting
api_count: 1
apis:
- baseURL: https://b2b.sertifier.com
  baseurl_source: declared
  description: Reusable custom key/value fields merged into credentials.
  name: Sertifier Attributes API
  slug: sertifier-attributes-api
- baseURL: https://b2b.sertifier.com
  baseurl_source: declared
  description: Verify API key validity.
  name: Sertifier Authentication API
  slug: sertifier-authentication-api
- baseURL: https://b2b.sertifier.com
  baseurl_source: declared
  description: Containers that bind a Design, Detail, and Email Template and issue credentials.
  name: Sertifier Campaigns API
  slug: sertifier-campaigns-api
- baseURL: https://b2b.sertifier.com
  baseurl_source: declared
  description: Individual issued credentials - retrieve, update, publish, and generate PDF links.
  name: Sertifier Credentials API
  slug: sertifier-credentials-api
- baseURL: https://b2b.sertifier.com
  baseurl_source: declared
  description: Visual designs applied to certificates and badges.
  name: Sertifier Designs API
  slug: sertifier-designs-api
- baseURL: https://b2b.sertifier.com
  baseurl_source: declared
  description: Descriptive metadata (title, skills, criteria) printed on a credential.
  name: Sertifier Details API
  slug: sertifier-details-api
- baseURL: https://b2b.sertifier.com
  baseurl_source: declared
  description: Templates used to deliver finished credentials to recipients.
  name: Sertifier Email Templates API
  slug: sertifier-email-templates-api
- baseURL: https://b2b.sertifier.com
  baseurl_source: declared
  description: Learners who receive credentials.
  name: Sertifier Recipients API
  slug: sertifier-recipients-api
- baseURL: https://b2b.sertifier.com
  baseurl_source: declared
  description: MODELED - inbound/outbound event automation. Not confirmed in the public reference.
  name: Sertifier Webhooks API
  slug: sertifier-webhooks-api
artifact_total: 26
collections:
- collection_type: open
  name: Sertifier Credential Attributes API
  slug: open-sertifier-attributes-api
- collection_type: open
  name: Sertifier Credential Attributes Authentication API
  slug: open-sertifier-authentication-api
- collection_type: open
  name: Sertifier Credential Attributes Campaigns API
  slug: open-sertifier-campaigns-api
- collection_type: open
  name: Sertifier Credential Attributes Credentials API
  slug: open-sertifier-credentials-api
- collection_type: open
  name: Sertifier Credential Attributes Designs API
  slug: open-sertifier-designs-api
- collection_type: open
  name: Sertifier Credential Attributes Details API
  slug: open-sertifier-details-api
- collection_type: open
  name: Sertifier Credential Attributes Email Templates API
  slug: open-sertifier-email-templates-api
- collection_type: open
  name: Sertifier Credential Attributes Recipients API
  slug: open-sertifier-recipients-api
- collection_type: open
  name: Sertifier Credential Attributes Webhooks API
  slug: open-sertifier-webhooks-api
- collection_type: open
  name: Sertifier Credential API
  slug: open-sertifier
common:
- group: other
  href: https://artifacts.apis.io/sertifier/capabilities/sertifier-capability-edges.yml
  title: Sertifier Business Capability Map
  type: CapabilityMap
  url: capabilities/sertifier-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/sertifier/agentic-access/sertifier-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sertifier-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/sertifier/security/sertifier-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sertifier-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/sertifier/authentication/sertifier-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sertifier-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sertifierco
- group: company
  title: ''
  type: Website
  url: https://sertifier.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.sertifier.com/
- group: commercial
  href: https://artifacts.apis.io/sertifier/plans/sertifier-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sertifier-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/sertifier/rate-limits/sertifier-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sertifier-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/sertifier/finops/sertifier-finops.yml
  title: ''
  type: FinOps
  url: finops/sertifier-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://sertifier.com/blog/
created: '2026-07-05'
description: Sertifier is a digital credential and certificate/badge management platform that lets organizations design, issue, verify, and analyze verifiable digital credentials (Open Badge-style certificates and badges) at scale. Beyond the web application, Sertifier exposes a REST Credential API (base https://b2b.sertifier.com, authenticated with a private secretKey header and an api-version header) so backend systems and LMS/CRM integrations can programmatically manage designs, credential details, email templates, campaigns, recipients, custom attributes, and issue and publish credentials the instant a learner completes a course. Sertifier has issued more than 10 million credentials across 70+ countries.
finops:
- has_sources: true
  method: generated
  name: Sertifier Finops
  primary_unit: ''
  service_category: Digital Credentialing and Certificates
  slug: sertifier-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sertifier.png
layout: provider
modified: '2026-07-05'
name: Sertifier
nav: Providers
network: true
overview: 'Sertifier publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Attributes API, Authentication API, Campaigns API, and 6 more. Tagged areas include Digital Credentials, Certificates, Badges, Open Badges, and Verifiable Credentials.


  The Sertifier catalog on APIs.io includes 1 Spectral governance ruleset.


  Sertifier''s developer surface includes authentication, documentation, engineering blog, and 8 more developer resources.'
plans:
- name: Sertifier Plans Pricing
  plan_count: 4
  slug: sertifier-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 3
  name: Sertifier Rate Limits
  slug: sertifier-rate-limits
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Sertifier API Rules
  rule_count: 65
  severity_counts:
    error: 62
    hint: 0
    info: 1
    warn: 2
  slug: sertifier-rules
score:
  band: thin
  composite: 27.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.59
      facet: regulatory
      mean: 18.4
      score: 7.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 29.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.3
  coverage:
    artifact_dirs: 17
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 52.4
    developer_ergonomics: 26.7
    discoverability: 73.2
    operational_transparency: 7.1
  previous_composite: 27.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/sertifier/sertifier-2026-09-02T154957.png
security:
- kind: authentication
  name: Sertifier Authentication
  slug: sertifier-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Sertifier Domain Security
  slug: sertifier-domain-security
  summary_line: TLSv1.3 · DMARC
slug: sertifier
tags:
- Digital Credentials
- Certificates
- Badges
- Open Badges
- Verifiable Credentials
- Credentialing
- EdTech
website: https://sertifier.com
---
