---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 44.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: 1ClickWebsite.ai Agentic Access
  operation_count: 22
  slug: 1clickwebsite-ai-agentic-access
  summary_line: 22 operations · 10 acting
api_count: 1
apis:
- description: Create complete V2 websites, generate Lead Gen mini-sites, manage white-label agency requests, and edit completed WordPress sites.
  name: 1ClickWebsite API
  slug: 1clickwebsite-api
- baseURL: https://www.1clickwebsite.ai
  baseurl_source: declared
  description: Create and manage Lead Gen V2 mini-site batches.
  name: 1ClickWebsite.ai Lead Gen API
  slug: 1clickwebsite-ai-lead-gen-api
- baseURL: https://www.1clickwebsite.ai
  baseurl_source: declared
  description: Machine-readable integration resources.
  name: 1ClickWebsite.ai Resources API
  slug: 1clickwebsite-ai-resources-api
- baseURL: https://www.1clickwebsite.ai
  baseurl_source: declared
  conformant_ops: 1
  description: Create and monitor complete V2 WordPress website builds.
  name: 1ClickWebsite.ai Site Creation API
  slug: 1clickwebsite-ai-site-creation-api
- baseURL: https://www.1clickwebsite.ai
  baseurl_source: declared
  description: Optional agency request flow for workspace templates, approval, and agency-owned builds.
  name: 1ClickWebsite.ai White-label Agency API
  slug: 1clickwebsite-ai-white-label-agency-api
- description: 'The public WordPress REST API (wp-json) of the 1ClickWebsite.ai website at www.1clickwebsite.ai: the route index of the site''s content management system, catalogued as one site surface rather than as '
  name: 1ClickWebsite.ai Website (WordPress REST)
  slug: 1clickwebsite-ai-website-wordpress-rest
artifact_total: 22
common:
- group: other
  href: https://artifacts.apis.io/1clickwebsite-ai/capabilities/1clickwebsite-ai-capability-edges.yml
  title: 1ClickWebsite.ai Business Capability Map
  type: CapabilityMap
  url: capabilities/1clickwebsite-ai-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/1clickwebsite-ai/conformance/1clickwebsite-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/1clickwebsite-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/1clickwebsite-ai/well-known/1clickwebsite-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/1clickwebsite-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/1clickwebsite-ai/hosts/1clickwebsite-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/1clickwebsite-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/1clickwebsite-ai/vendors/1clickwebsite-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/1clickwebsite-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.1clickwebsite.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.1clickwebsite.ai/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.1clickwebsite.ai/docs/plans
- group: start
  title: ''
  type: Login
  url: https://www.1clickwebsite.ai/login
- group: docs
  title: ''
  type: Documentation
  url: https://www.1clickwebsite.ai/docs
- group: company
  title: ''
  type: Blog
  url: https://www.1clickwebsite.ai/blog
- group: docs
  title: ''
  type: APIReference
  url: https://www.1clickwebsite.ai/docs/api
- group: auth
  href: https://artifacts.apis.io/1clickwebsite-ai/security/1clickwebsite-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/1clickwebsite-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://1clickwebsite.ai/
- group: commercial
  href: https://artifacts.apis.io/1clickwebsite-ai/terms/1clickwebsite-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/1clickwebsite-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/1clickwebsite-ai/privacy/1clickwebsite-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/1clickwebsite-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/1clickwebsite-ai/eligibility/1clickwebsite-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/1clickwebsite-ai-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/1clickwebsite-ai/data-license/1clickwebsite-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/1clickwebsite-ai-data-license.yml
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://1clickwebsite.ai/openapi.json
  - status: null
    url: https://www.1clickwebsite.ai/openapi.json
  - status: 401
    url: https://www.1clickwebsite.ai/api/mcp
  - status: 200
    url: https://1clickwebsite.ai/
  reason: partner-login
  state: gated
created: '2026-10-31'
description: 1ClickWebsite.ai provides a platform that launches SEO‑optimized WordPress sites in minutes. Users fill a brief intake form and the service automatically designs, builds, and deploys a professional site with built‑in SEO, content, and branding. It targets agencies and freelancers who need to deliver client‑ready websites quickly, offering plans starting at $49/month and handling over 5,000 sites generated. The platform includes features like lead‑generation tools, white‑label agency options, and AI‑assisted site editing, aiming to streamline the web‑development workflow and reduce time‑to‑launch for WordPress sites.
image: https://1clickwebsite.ai/brand/og-image.png
json_schemas:
- name: LeadGenBatchCreateRequest
  property_count: 12
  slug: 1clickwebsite-ai-lead-gen-batch-create-request
- name: LeadGenBatchUpdateRequest
  property_count: 6
  slug: 1clickwebsite-ai-lead-gen-batch-update-request
- name: LeadGenBatchUpdateResponse
  property_count: 12
  slug: 1clickwebsite-ai-lead-gen-batch-update-response
- name: SiteCreateRequest
  property_count: 35
  slug: 1clickwebsite-ai-site-create-request
- name: SiteStatus
  property_count: 12
  slug: 1clickwebsite-ai-site-status
- name: SiteTemplate
  property_count: 10
  slug: 1clickwebsite-ai-site-template
jsonld:
- class_count: 19
  name: 1Clickwebsite Ai Context
  property_count: 100
  slug: 1clickwebsite-ai-context
layout: provider
modified: '2026-10-31'
name: 1ClickWebsite.ai
nav: Providers
network: true
overview: '1ClickWebsite.ai publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Lead Gen API, Resources API, Site Creation API, and 3 more. Tagged areas include Company, SEO, WordPress, Agency, and Automation.


  The 1ClickWebsite.ai catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  1ClickWebsite.ai''s developer surface includes pricing, documentation, engineering blog, API reference, and 14 more developer resources.'
plans:
- name: 1ClickWebsite.ai Plans Pricing
  plan_count: 3
  slug: 1clickwebsite-ai-plans-pricing
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 57
  extends:
  - spectral:oas
  name: 1ClickWebsite.ai API Rules
  rule_count: 16
  severity_counts:
    error: 11
    hint: 0
    info: 2
    warn: 3
  slug: 1clickwebsite-ai-rules
score:
  band: thin
  composite: 31.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.69
  coverage:
    artifact_dirs: 30
    catalog_earned: 59.5
    catalog_earned_first_party: 12.0
    catalog_gap: 55.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 18.2
    contract_quality: 24.0
    developer_ergonomics: 18.6
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 31.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/1clickwebsite-ai/1clickwebsite-ai-2026-12-08T090426.png
security:
- kind: authentication
  name: 1ClickWebsite.ai Authentication
  slug: 1clickwebsite-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: 1ClickWebsite.ai Domain Security
  slug: 1clickwebsite-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: lead-gen
  slug: 1clickwebsite-ai-lead-gen
  url: https://artifacts.apis.io/1clickwebsite-ai/skills/1clickwebsite-ai-lead-gen.md
- name: site-creation
  slug: 1clickwebsite-ai-site-creation
  url: https://artifacts.apis.io/1clickwebsite-ai/skills/1clickwebsite-ai-site-creation.md
- name: site-editing-ocf
  slug: 1clickwebsite-ai-site-editing-ocf
  url: https://artifacts.apis.io/1clickwebsite-ai/skills/1clickwebsite-ai-site-editing-ocf.md
- name: white-label-agency
  slug: 1clickwebsite-ai-white-label-agency
  url: https://artifacts.apis.io/1clickwebsite-ai/skills/1clickwebsite-ai-white-label-agency.md
slug: 1clickwebsite-ai
tags:
- Company
- SEO
- WordPress
- Agency
- Automation
website: https://1clickwebsite.ai/
---
