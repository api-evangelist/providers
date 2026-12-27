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
  score: 14.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Send emails directly from client-side JavaScript without a backend server
  name: EmailJS
  slug: emailjs
- baseURL: https://emailjs.com
  baseurl_source: declared
  description: EmailJS API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-21); not the provider's own document.
  name: EmailJS API
  slug: emailjs-api
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/emailjs/plans/emailjs-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/emailjs-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/emailjs/rules/emailjs-rules.yml
  title: ''
  type: Spectral
  url: rules/emailjs-rules.yml
- group: design
  href: https://artifacts.apis.io/emailjs/json-ld/emailjs-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/emailjs-context.jsonld
- group: design
  href: https://artifacts.apis.io/emailjs/vocabulary/emailjs-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/emailjs-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/emailjs/data-model/emailjs-data-model.yml
  title: ''
  type: DataModel
  url: data-model/emailjs-data-model.yml
- group: design
  href: https://artifacts.apis.io/emailjs/conformance/emailjs-conformance.yml
  title: ''
  type: Conformance
  url: conformance/emailjs-conformance.yml
- group: agent
  href: https://artifacts.apis.io/emailjs/llms/emailjs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/emailjs-llms.txt
- group: other
  href: https://artifacts.apis.io/emailjs/hosts/emailjs-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/emailjs-hosts.yml
- group: build
  href: https://artifacts.apis.io/emailjs/integrations/emailjs-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/emailjs-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/emailjs/vendors/emailjs-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/emailjs-vendors.yml
- group: build
  href: https://artifacts.apis.io/emailjs/packages/emailjs-packages.yml
  title: ''
  type: SDKs
  url: packages/emailjs-packages.yml
- group: build
  href: https://artifacts.apis.io/emailjs/packages/emailjs-packages.yml
  title: ''
  type: Packages
  url: packages/emailjs-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.emailjs.com/legal/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.emailjs.com/legal/privacy-policy/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.emailjs.com/pricing/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/emailjs-com
- group: docs
  title: ''
  type: Documentation
  url: https://www.emailjs.com/docs/tutorial/overview/
- group: auth
  href: https://artifacts.apis.io/emailjs/security/emailjs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/emailjs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.emailjs.com/docs/
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
coverage:
  checked: '2026-12-21'
  detail: Documentation is HTML only and no OpenAPI/AsyncAPI/GraphQL spec was found.
  evidence:
  - status: 200
    url: https://www.emailjs.com/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-05-28'
description: EmailJS enables developers to send email directly from client‑side JavaScript without needing a backend server. It provides a dashboard for managing email templates, supports multiple email service providers, and offers both free and paid plans with varying volume limits and dedicated support for premium users.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/emailjs.png
json_schemas:
- name: PostApiV10EmailSendRequest
  property_count: 4
  slug: emailjs-post-api-v10-email-send-request
jsonld:
- class_count: 1
  name: Emailjs Context
  property_count: 4
  slug: emailjs-context
layout: provider
modified: '2026-05-28'
name: EmailJS
nav: Providers
network: true
overview: 'EmailJS is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Email and Public APIs.


  The EmailJS catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  EmailJS''s developer surface includes pricing, documentation, and 18 more developer resources.'
plans:
- name: EmailJS Plans Pricing
  plan_count: 4
  slug: emailjs-plans-pricing
random_paper: 21
rules:
- authorship: generated
  effective_rule_count: 70
  extends:
  - spectral:oas
  name: EmailJS API Rules
  rule_count: 29
  severity_counts:
    error: 27
    hint: 0
    info: 1
    warn: 1
  slug: emailjs-rules
score:
  band: thin
  composite: 27.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.21
      facet: regulatory
      mean: 15.1
      score: 16.5
      weight: 0.15
    base: 27.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.47
  coverage:
    artifact_dirs: 20
    catalog_earned: 55.2
    catalog_earned_first_party: 12.0
    catalog_gap: 59.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 23.3
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 19.9
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 4.2
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/emailjs/emailjs-2026-06-20T180622.png
security:
- kind: domain-security
  name: EmailJS Domain Security
  slug: emailjs-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: emailjs
tags:
- Email
- Public APIs
website: https://www.emailjs.com/docs/
---
