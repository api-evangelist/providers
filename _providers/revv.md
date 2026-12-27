---
access_model:
  confidence: high
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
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
    auth_clarity: bearer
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 6
common:
- group: operate
  href: https://artifacts.apis.io/revv/rate-limits/revv-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/revv-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/revv/security/revv-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/revv-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.revv.so/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/revvsales
- group: commercial
  href: https://artifacts.apis.io/revv/plans/revv-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/revv-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/revv/authentication/revv-authentication.yml
  title: ''
  type: Authentication
  url: authentication/revv-authentication.yml
- group: design
  href: https://artifacts.apis.io/revv/lifecycle/revv-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/revv-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/revv/security/revv-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/revv-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.revv.so/trust/security.html
- group: auth
  title: ''
  type: Compliance
  url: https://www.revv.so/trust/security.html
- group: agent
  href: https://artifacts.apis.io/revv/llms/revv-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/revv-llms.txt
- group: commercial
  title: ''
  type: Pricing
  url: https://www.revv.so/pricing.html
- group: start
  title: ''
  type: SignUp
  url: https://www.revv.so/signup/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.revv.so/termsofuse.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.revv.so/privacy.html
- group: company
  title: ''
  type: Blog
  url: https://www.revv.so/blog/
- group: commercial
  href: https://artifacts.apis.io/revv/terms/revv-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/revv-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/revv/privacy/revv-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/revv-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/revv/compliance/revv-compliance.yml
  title: ''
  type: Attestations
  url: compliance/revv-compliance.yml
- group: other
  href: https://artifacts.apis.io/revv/eligibility/revv-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/revv-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/revv/ai-preferences/revv-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/revv-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/revv/data-license/revv-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/revv-data-license.yml
coverage:
  checked: '2026-08-14'
  detail: Revv's API is still advertised and priced on a frozen 2021 Webflow marketing site, but every surface behind it is dead after the LegalZoom acquisition — build.revv.so, the API reference named in Revv's own API-pricing FAQ, returns a Postman "Not found" 404, all ~200 www.revv.so/docs/* articles still in the sitemap return nginx 502, and api./apidocs./docs./help./app.revv.so all serve the LegalZoom single-page-app shell.
  evidence:
  - status: 404
    url: https://build.revv.so/
  - status: 502
    url: https://www.revv.so/docs/authenticate-your-revv-api
  - status: 200
    url: https://apidocs.revv.so/
  - status: 200
    url: https://www.revv.so/developers/api-pricing.html
  reason: defunct
  state: none
created: '2026-07-17'
description: 'Revv (formerly RevvSales) is a document automation and electronic-signature platform that helps businesses prepare, automate, and execute business paperwork such as sales contracts, proposals, and agreements. The product offers 1,000+ customizable document templates, drag-and-drop editing, rule-based approval workflows, eSignatures with audit trails, real-time collaboration, and analytics, plus integrations with Salesforce, HubSpot, Google Sheets, and Zapier alongside a native REST API. Founded in India and backed by Lightspeed Venture Partners, Revv was acquired by LegalZoom (announced 2022-10-17). The marketing site still sells the API and publishes a per-document price list ($4.00 / $2.00 / $1.50 by annual volume, OAuth 2.0, webhooks, API logs, free sandbox accounts), but every developer surface behind it is gone: the API reference host build.revv.so returns 404 from a Postman-hosted "Not found" page, all ~200 www.revv.so/docs/* help articles still listed in the sitemap
  return nginx 502, and the api., apidocs., docs., help. and app. subdomains all serve the LegalZoom application shell. No Revv OpenAPI, AsyncAPI, GraphQL SDL, Postman collection, MCP server or agent card is published anywhere.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/revv.png
layout: provider
modified: '2026-08-14'
name: Revv
nav: Providers
network: true
overview: 'Revv is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Document Automation, E-Signature, Contract Management, and Sales Enablement.


  Revv''s developer surface includes authentication, pricing, signup flow, engineering blog, and 18 more developer resources.'
plans:
- name: Revv Plans Pricing
  plan_count: 3
  slug: revv-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 0
  name: Revv Rate Limits
  slug: revv-rate-limits
score:
  band: thin
  composite: 30.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    base: 28.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.73
  coverage:
    artifact_dirs: 18
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 93.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 48.2
    operational_transparency: 14.3
  previous_composite: 30.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/revv/revv-2026-09-02T153731.png
security:
- kind: authentication
  name: Revv Authentication
  slug: revv-authentication
  summary_line: oauth2 · 2 schemes
- kind: domain-security
  name: Revv Domain Security
  slug: revv-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Revv Vulnerability Disclosure
  slug: revv-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
- kind: trust-center
  name: Revv Trust Center
  slug: revv-trust-center
  summary_line: ISO 27001:2013, SAS 70 / SOC 2, ISO 27001:2013, SAS 70 / SSAE 16, PCI DSS, GDPR
slug: revv
tags:
- Company
- Document Automation
- E-Signature
- Contract Management
- Sales Enablement
- Workflow Automation
- Software-as-a-Service
website: https://www.revv.so/
---
