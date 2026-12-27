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
  href: https://artifacts.apis.io/bttn/security/bttn-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bttn-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/bttn/llms/bttn-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bttn-llms.txt
- group: company
  title: ''
  type: Website
  url: https://bttnusa.com/
- group: company
  title: ''
  type: Blog
  url: https://bttnusa.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://bttnusa.com/contact-us/
- group: operate
  title: ''
  type: FAQ
  url: https://bttnusa.com/faqs/
- group: company
  title: ''
  type: About
  url: https://bttnusa.com/about-us/
- group: start
  title: ''
  type: SignUp
  url: https://bttnusa.com/register
- group: start
  title: ''
  type: Login
  url: https://bttnusa.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bttnusa.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bttnusa.com/privacy-policy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/bttn-usa/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/bttnusa
- group: commercial
  href: https://artifacts.apis.io/bttn/terms/bttn-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bttn-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bttn/privacy/bttn-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bttn-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bttn/eligibility/bttn-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bttn-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/bttn/ai-preferences/bttn-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/bttn-ai-preferences.yml
coverage:
  checked: '2026-08-08'
  detail: bttn sells medical supplies through a buyer-facing BigCommerce/Catalyst storefront at bttnusa.com with no developer section anywhere in its sitemap, and the host answers 200 with the same HTML catch-all for /openapi.json, /llms.txt, /graphql and every /.well-known/* path, identical to a control path that cannot exist.
  evidence:
  - status: 200
    url: https://www.bttnusa.com/zzz-nonexistent-ae-probe
  - status: 404
    url: https://www.bttnusa.com/api-docs
  - status: 404
    url: https://www.bttnusa.com/api
  - status: 200
    url: https://www.bttnusa.com/.well-known/agent-card.json
  - status: 200
    url: https://store-miy8j1e3ug-1.mybigcommerce.com/xmlsitemap.php?type=pages&page=1
  reason: no-developer-program
  state: none
created: '2026-08-08'
description: bttn (bttn Inc., trading online as bttnusa.com) is a Seattle, Washington based business-to-business e-commerce marketplace and wholesale distributor of medical supplies, lab equipment and pharmaceuticals, selling name-brand consumables to clinics, dental, veterinary and physical-therapy practices, clinical laboratories, home-healthcare providers and other healthcare buyers across the United States. Founded in 2021 by JT Garwood and Jack Miller and backed by Tiger Global, the company operates a self-serve online storefront carrying 60,000+ catalog products with bulk and volume pricing, same- or next-business-day shipping, quote requests, purchase-order and invoice payment, shopping lists, quick-order pads and recurring reorder tooling. The storefront is a BigCommerce commerce back end fronted by a Catalyst/Next.js application. bttn publishes no public developer program, API reference, or machine-readable API contract; its e-commerce surface is buyer-facing only.
image: https://www.bttnusa.com/icon.png
layout: provider
modified: '2026-08-08'
name: bttn
nav: Providers
network: true
overview: 'bttn is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Medical Supplies, Healthcare, E-Commerce, and Marketplace.


  bttn''s developer surface includes engineering blog, support, FAQ, signup flow, and 13 more developer resources.'
random_paper: 0
score:
  band: emerging
  composite: 14.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.59
      facet: regulatory
      mean: 12.1
      score: 8.2
      weight: 0.15
    base: 15.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.43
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
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 14.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bttn/bttn-2026-09-02T144952.png
security:
- kind: domain-security
  name: bttn Domain Security
  slug: bttn-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: bttn
tags:
- Company
- Medical Supplies
- Healthcare
- E-Commerce
- Marketplace
- Wholesale
- Distribution
- Procurement
- B2B
website: https://bttnusa.com/
---
