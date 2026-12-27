---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: platform
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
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
  score: 22.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 18
  human_in_the_loop: 0
  name: Recruitee Agentic Access
  operation_count: 31
  slug: recruitee-agentic-access
  summary_line: 31 operations · 18 acting
api_count: 10
apis:
- description: REST API for admin-side ATS operations including candidates, offers (job openings), placements, departments, requisitions, tags, evaluations, scheduled interviews, mailbox messages, and reports. All e
  name: Recruitee Company (ATS) API
  slug: company-api
- description: Public, read-only API used by careers sites and embedded job widgets to fetch published offers, departments, and locations for unauthenticated job seekers. Backs the careers.recruitee.com hosted pages
  name: Recruitee Careers Site API
  slug: careers-site-api
- description: Subscribe to ATS events such as candidate created, candidate stage changed, offer published, evaluation created, and interview scheduled to drive event-driven integrations and HRIS synchronization.
  name: Recruitee Webhooks
  slug: webhooks
- baseURL: https://api.recruitee.com/c/{company_id}
  baseurl_source: declared
  description: The C API from Recruitee — 11 operation(s) for c.
  name: Recruitee C API
  phrasing_intents:
  - id: attachments-post
    intent: Upload an offer or candidate file
    question: How do I upload an offer letter to a candidate's application?
  - id: candidates-post
    intent: Add a candidate
    question: How do I add a new candidate to my ATS manually?
  - id: candidates-get
    intent: List candidates
    question: What candidates are in my applicant tracking system?
  - id: candidatesid-get
    intent: Get a candidate
    question: What details are stored for a specific candidate?
  - id: candidatesid-patch
    intent: Update a candidate
    question: How do I update a candidate's details?
  - id: candidatesid-delete
    intent: Delete a candidate
    question: How do I remove a candidate from my ATS?
  - id: candidatesidnotes
    intent: List a candidate's notes
    question: What interview notes have been added for a candidate?
  - id: candidatesidupdate_cv
    intent: Update a candidate's CV file
    question: How do I replace a candidate's CV with a new file?
  phrasing_ops: 17
  slug: recruitee-c-api
- baseURL: https://api.recruitee.com/c/{company_id}
  baseurl_source: declared
  description: The I API from Recruitee — 2 operation(s) for i.
  name: Recruitee I API
  phrasing_intents:
  - id: analytics
    intent: Send analytics data to a partner
    question: How do I send analytics data from my partner integration?
  - id: timeline
    intent: Get the partner's timeline
    question: What's the latest activity on my partner's timeline?
  phrasing_ops: 2
  slug: recruitee-i-api
- baseURL: https://api.recruitee.com/c/{company_id}
  baseurl_source: declared
  conformant_ops: 0
  description: The Offers API from Recruitee — 3 operation(s) for offers.
  name: Recruitee Offers API
  phrasing_intents:
  - id: offers
    intent: List published job offers
    question: What jobs are currently open at the company?
  - id: offersid
    intent: Get a job offer
    question: What does a specific job offer include?
  - id: offersoffer_idcandidates
    intent: Apply for a hiring offer
    question: How do I submit an application for a job offer through the API?
  phrasing_ops: 3
  slug: recruitee-offers-api
- baseURL: https://api.recruitee.com/c/{company_id}
  baseurl_source: declared
  description: The P API from Recruitee — 5 operation(s) for p.
  name: Recruitee P API
  phrasing_intents:
  - id: post-partner-regenerate-secret
    intent: Regenerate a partner's secret
    question: How do I rotate the secret key for a partner integration?
  - id: get-candidate-reports
    intent: Get a candidate's reports
    question: What reports exist for a candidate in my partner integration?
  - id: post-reports
    intent: Submit a candidate's test report
    question: How do I send a test result back to a partner for a candidate?
  - id: patch-reports
    intent: Update a test report
    question: Can I change the score on a report I already submitted?
  - id: delete-reports
    intent: Delete a report
    question: How do I delete a test report I sent by mistake?
  - id: post-partner
    intent: Create a partner integration
    question: How do I add a new partner integration to my company?
  - id: patch-partner
    intent: Update a partner integration
    question: Can I change the name or logo of an existing partner?
  - id: get-partner
    intent: Get a partner's details
    question: What name and URLs are set on a partner integration?
  phrasing_ops: 9
  slug: recruitee-p-api
artifact_total: 14
common:
- group: other
  href: https://artifacts.apis.io/recruitee/capabilities/recruitee-capability-edges.yml
  title: Recruitee Business Capability Map
  type: CapabilityMap
  url: capabilities/recruitee-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/recruitee/plans/recruitee-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/recruitee-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/recruitee/agentic-access/recruitee-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/recruitee-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/recruitee/rules/recruitee-rules.yml
  title: ''
  type: Spectral
  url: rules/recruitee-rules.yml
- group: auth
  title: ''
  type: Compliance
  url: https://recruitee.com/compliance
- group: design
  href: https://artifacts.apis.io/recruitee/errors/recruitee-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/recruitee-problem-types.yml
- group: design
  href: https://artifacts.apis.io/recruitee/conformance/recruitee-conformance.yml
  title: ''
  type: Conformance
  url: conformance/recruitee-conformance.yml
- group: agent
  href: https://artifacts.apis.io/recruitee/llms/recruitee-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/recruitee-llms.txt
- group: auth
  href: https://artifacts.apis.io/recruitee/well-known/recruitee-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/recruitee-support-security.txt
- group: auth
  href: https://artifacts.apis.io/recruitee/well-known/recruitee-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/recruitee-status-security.txt
- group: agent
  href: https://artifacts.apis.io/recruitee/well-known/recruitee-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/recruitee-well-known.yml
- group: other
  href: https://artifacts.apis.io/recruitee/hosts/recruitee-hosts.yml
  title: ''
  type: Hosts
  url: hosts/recruitee-hosts.yml
- group: build
  href: https://artifacts.apis.io/recruitee/integrations/recruitee-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/recruitee-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/recruitee/vendors/recruitee-vendors.yml
  title: ''
  type: Vendors
  url: vendors/recruitee-vendors.yml
- group: build
  href: https://artifacts.apis.io/recruitee/packages/recruitee-packages.yml
  title: ''
  type: SDKs
  url: packages/recruitee-packages.yml
- group: build
  href: https://artifacts.apis.io/recruitee/packages/recruitee-packages.yml
  title: ''
  type: Packages
  url: packages/recruitee-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://recruitee.com/terms
- group: operate
  title: ''
  type: Support
  url: https://support.recruitee.com/en
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://recruitee.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/recruitee/scopes/recruitee-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/recruitee-scopes.yml
- group: auth
  href: https://artifacts.apis.io/recruitee/authentication/recruitee-authentication.yml
  title: ''
  type: Authentication
  url: authentication/recruitee-authentication.yml
- group: auth
  href: https://artifacts.apis.io/recruitee/security/recruitee-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/recruitee-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/recruitee/security/recruitee-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/recruitee-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/recruitee
- group: company
  title: ''
  type: Website
  url: https://recruitee.com
- group: other
  title: ''
  type: Parent Company
  url: https://tellent.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.recruitee.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.recruitee.com/reference/getting-started
- group: operate
  title: ''
  type: Help Center
  url: https://support.recruitee.com
- group: commercial
  title: ''
  type: Pricing
  url: https://recruitee.com/pricing
- group: start
  title: ''
  type: Signup
  url: https://app.recruitee.com/#/signup
- group: operate
  title: ''
  type: StatusPage
  url: https://status.recruitee.com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/recruitee
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.recruitee.com/llms.txt
- group: commercial
  href: https://artifacts.apis.io/recruitee/terms/recruitee-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/recruitee-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/recruitee/privacy/recruitee-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/recruitee-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/recruitee/compliance/recruitee-compliance.yml
  title: ''
  type: Attestations
  url: compliance/recruitee-compliance.yml
- group: other
  href: https://artifacts.apis.io/recruitee/eligibility/recruitee-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/recruitee-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/recruitee/data-license/recruitee-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/recruitee-data-license.yml
created: '2026-05-11'
description: Recruitee (part of Tellent) is a collaborative applicant tracking system (ATS) and recruiting platform that helps growing companies build hiring pipelines, publish careers sites, manage candidates, schedule interviews, and collaborate on hiring decisions. Its REST API at https://api.recruitee.com exposes endpoints for candidates, offers, placements, departments, tags, evaluations, interviews, mailboxes, and reports, scoped to a company by the path segment /c/{company_id}. Authentication uses a Bearer personal API token generated from Settings, Apps and plugins, Personal API tokens, with permissions inherited from the creator's Hiring role.
finops:
- has_sources: true
  method: derived
  name: Recruitee Finops
  primary_unit: ''
  service_category: ''
  slug: recruitee-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/recruitee.png
layout: provider
modified: '2026-05-11'
name: Recruitee
nav: Providers
network: true
overview: 'Recruitee publishes 10 API contracts, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including C API, I API, Offers API, and 4 more. Tagged areas include Recruiting, Applicant Tracking, Human Resources, Hiring, and Careers Site.


  The Recruitee catalog on APIs.io includes 1 Spectral governance ruleset.


  Recruitee''s developer surface includes support, authentication, documentation, API reference, pricing, signup flow, and 33 more developer resources.'
plans:
- name: Recruitee Plans Pricing
  plan_count: 3
  slug: recruitee-plans-pricing
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: Recruitee API Rules
  rule_count: 10
  severity_counts:
    error: 5
    hint: 0
    info: 1
    warn: 4
  slug: recruitee-rules
score:
  band: strong
  composite: 57.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.07
      facet: regulatory
      mean: 18.8
      score: 39.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.48
  coverage:
    artifact_dirs: 33
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 91.5
    contract_governance: 18.2
    contract_quality: 56.3
    developer_ergonomics: 39.5
    discoverability: 89.3
    operational_transparency: 28.6
  previous_composite: 57.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 75.0
      derived: 0
      marker_coverage: 100.0
      total: 4
    mcp: derived
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 39.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/recruitee/recruitee-2026-06-20T192710.png
security:
- kind: authentication
  name: Recruitee Authentication
  slug: recruitee-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Recruitee Domain Security
  slug: recruitee-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Recruitee Trust Center
  slug: recruitee-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: recruitee
tags:
- Recruiting
- Applicant Tracking
- Human Resources
- Hiring
- Careers Site
- Tellent
website: https://recruitee.com
---
