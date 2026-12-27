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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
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
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: ORCID Agentic Access
  operation_count: 16
  slug: orcid-agentic-access
  summary_line: 16 operations
api_count: 16
apis:
- description: The ORCID Member API allows member organizations to read, write, and update data on ORCID records with user permission.
  name: ORCID Member API
  slug: orcid-member-api
- baseURL: https://pub.orcid.org/v3.0
  baseurl_source: declared
  description: The Address API from ORCID — 1 operation(s) for address.
  name: ORCID Address API
  phrasing_intents:
  - id: getAddress
    intent: List countries and regions on a record
    question: Which countries and regions are on a researcher's ORCID record?
  phrasing_ops: 1
  slug: orcid-address-api
- baseURL: https://pub.orcid.org/v3.0
  baseurl_source: declared
  description: The Educations API from ORCID — 1 operation(s) for educations.
  name: ORCID Educations API
  phrasing_intents:
  - id: getEducations
    intent: Get a researcher's education affiliations
    question: What degrees and education history does a researcher have?
  phrasing_ops: 1
  slug: orcid-educations-api
- baseURL: https://pub.orcid.org/v3.0
  baseurl_source: declared
  description: The Email API from ORCID — 1 operation(s) for email.
  name: ORCID Email API
  phrasing_intents:
  - id: getEmail
    intent: Get the public email addresses on an ORCID record
    question: What email addresses are on a researcher's ORCID record?
  phrasing_ops: 1
  slug: orcid-email-api
- baseURL: https://pub.orcid.org/v3.0
  baseurl_source: declared
  description: The Employments API from ORCID — 1 operation(s) for employments.
  name: ORCID Employments API
  phrasing_intents:
  - id: getEmployments
    intent: List a researcher's employment affiliations
    question: What jobs has a researcher held according to their ORCID record?
  phrasing_ops: 1
  slug: orcid-employments-api
- baseURL: https://pub.orcid.org/v3.0
  baseurl_source: declared
  description: The External Identifiers API from ORCID — 1 operation(s) for external identifiers.
  name: ORCID External Identifiers API
  phrasing_intents:
  - id: getExternalIdentifiers
    intent: List a researcher's external identifiers
    question: What ORCID iDs are linked to a researcher's ORCID record?
  phrasing_ops: 1
  slug: orcid-external-identifiers-api
- baseURL: https://pub.orcid.org/v3.0
  baseurl_source: declared
  description: The Fundings API from ORCID — 1 operation(s) for fundings.
  name: ORCID Fundings API
  phrasing_intents:
  - id: getFundings
    intent: Get a researcher's funding activities
    question: Which grants and funding awards has a researcher received?
  phrasing_ops: 1
  slug: orcid-fundings-api
- baseURL: https://pub.orcid.org/v3.0
  baseurl_source: declared
  description: The Keywords API from ORCID — 1 operation(s) for keywords.
  name: ORCID Keywords API
  phrasing_intents:
  - id: getKeywords
    intent: Get keywords from an ORCID record
    question: What keywords are associated with a researcher's ORCID record?
  phrasing_ops: 1
  slug: orcid-keywords-api
- baseURL: https://pub.orcid.org/v3.0
  baseurl_source: declared
  description: The Other Names API from ORCID — 1 operation(s) for other names.
  name: ORCID Other Names API
  phrasing_intents:
  - id: getOtherNames
    intent: List alternative names on an ORCID record
    question: What other names are listed on a researcher's ORCID record?
  phrasing_ops: 1
  slug: orcid-other-names-api
- baseURL: https://pub.orcid.org/v3.0
  baseurl_source: declared
  description: The Peer Reviews API from ORCID — 1 operation(s) for peer reviews.
  name: ORCID Peer Reviews API
  phrasing_intents:
  - id: getPeerReviews
    intent: List a researcher's peer reviews
    question: Which peer reviews has a researcher published?
  phrasing_ops: 1
  slug: orcid-peer-reviews-api
- baseURL: https://pub.orcid.org/v3.0
  baseurl_source: declared
  description: The Person API from ORCID — 1 operation(s) for person.
  name: ORCID Person API
  phrasing_intents:
  - id: getPerson
    intent: Get a researcher's biographical record
    question: How do I get a researcher's name, affiliation and other biographical details from ORCID?
  phrasing_ops: 1
  slug: orcid-person-api
- baseURL: https://pub.orcid.org/v3.0
  baseurl_source: declared
  description: The Personal Details API from ORCID — 1 operation(s) for personal details.
  name: ORCID Personal Details API
  phrasing_intents:
  - id: getPersonalDetails
    intent: Get a researcher's name and biography
    question: What name and biography are on a researcher's public ORCID record?
  phrasing_ops: 1
  slug: orcid-personal-details-api
- baseURL: https://pub.orcid.org/v3.0
  baseurl_source: declared
  description: The Record API from ORCID — 1 operation(s) for record.
  name: ORCID Record API
  phrasing_intents:
  - id: getRecord
    intent: Get a full ORCID record
    question: How do I get a researcher's full ORCID record?
  phrasing_ops: 1
  slug: orcid-record-api
- baseURL: https://pub.orcid.org/v3.0
  baseurl_source: declared
  description: The Researcher Urls API from ORCID — 1 operation(s) for researcher urls.
  name: ORCID Researcher Urls API
  phrasing_intents:
  - id: getResearcherUrls
    intent: List a researcher's profile links
    question: What links does a researcher have on their ORCID profile?
  phrasing_ops: 1
  slug: orcid-researcher-urls-api
- baseURL: https://pub.orcid.org/v3.0
  baseurl_source: declared
  description: The Summary API from ORCID — 1 operation(s) for summary.
  name: ORCID Summary API
  phrasing_intents:
  - id: getSummary
    intent: Get a summary of validated and self-asserted record items
    question: What does a researcher have in their ORCID record?
  phrasing_ops: 1
  slug: orcid-summary-api
- baseURL: https://pub.orcid.org/v3.0
  baseurl_source: declared
  description: The Works API from ORCID — 2 operation(s) for works.
  name: ORCID Works API
  phrasing_intents:
  - id: getWorks
    intent: Get a researcher's works
    question: What publications does a researcher have in ORCID?
  - id: getWorksBulk
    intent: Fetch specific works by put-code
    question: Can I fetch only certain works from a researcher's record using their put-codes?
  phrasing_ops: 2
  slug: orcid-works-api
artifact_total: 37
collections:
- collection_type: open
  name: ORCID Public Address API
  slug: open-orcid-address-api
- collection_type: open
  name: ORCID Public Address Educations API
  slug: open-orcid-educations-api
- collection_type: open
  name: ORCID Public Address Email API
  slug: open-orcid-email-api
- collection_type: open
  name: ORCID Public Address Employments API
  slug: open-orcid-employments-api
- collection_type: open
  name: ORCID Public Address External Identifiers API
  slug: open-orcid-external-identifiers-api
- collection_type: open
  name: ORCID Public Address Fundings API
  slug: open-orcid-fundings-api
- collection_type: open
  name: ORCID Public Address Keywords API
  slug: open-orcid-keywords-api
- collection_type: open
  name: ORCID Public Address Other Names API
  slug: open-orcid-other-names-api
- collection_type: open
  name: ORCID Public Address Person API
  slug: open-orcid-person-api
- collection_type: open
  name: ORCID Public Address Personal Details API
  slug: open-orcid-personal-details-api
- collection_type: open
  name: ORCID Public Address Record API
  slug: open-orcid-record-api
- collection_type: open
  name: ORCID Public Address Researcher Urls API
  slug: open-orcid-researcher-urls-api
- collection_type: open
  name: ORCID Public Address Summary API
  slug: open-orcid-summary-api
- collection_type: open
  name: ORCID Public Address Works API
  slug: open-orcid-works-api
- collection_type: open
  name: ORCID Public API
  slug: open-orcid
common:
- group: commercial
  href: https://artifacts.apis.io/orcid/plans/orcid-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/orcid-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/orcid/rate-limits/orcid-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/orcid-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/orcid/finops/orcid-finops.yml
  title: ''
  type: FinOps
  url: finops/orcid-finops.yml
- group: other
  href: https://artifacts.apis.io/orcid/capabilities/orcid-capability-edges.yml
  title: ORCID Business Capability Map
  type: CapabilityMap
  url: capabilities/orcid-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/orcid/agentic-access/orcid-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/orcid-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/orcid/security/orcid-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/orcid-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/orcid
- group: start
  title: ''
  type: Portal
  url: https://orcid.org/
- group: docs
  title: ''
  type: Documentation
  url: https://info.orcid.org/documentation/
- group: start
  title: ''
  type: GettingStarted
  url: https://info.orcid.org/documentation/api-tutorials/
- group: auth
  title: ''
  type: Authentication
  url: https://info.orcid.org/documentation/api-tutorials/api-tutorial-get-and-authenticated-orcid-id/
- group: start
  title: ''
  type: Signup
  url: https://orcid.org/register
- group: start
  title: ''
  type: Login
  url: https://orcid.org/signin
- group: commercial
  title: ''
  type: TermsOfService
  url: https://info.orcid.org/terms-and-conditions-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://info.orcid.org/privacy-policy/
- group: operate
  title: ''
  type: Support
  url: https://support.orcid.org/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ORCID
- group: company
  title: ''
  type: Website
  url: https://orcid.org/
- group: other
  href: https://artifacts.apis.io/orcid/privacy/orcid-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/orcid-privacy-policy.yml
created: '2025-02-06'
description: ORCID provides a persistent digital identifier (an ORCID iD) that you own and control, and that distinguishes you from every other researcher. ORCID provides a public API for reading data from ORCID records and a member API for creating and updating records.
finops:
- has_sources: false
  method: generated
  name: ORCID Finops
  primary_unit: request
  service_category: API
  slug: orcid-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/orcid.png
layout: provider
modified: '2026-05-19'
name: ORCID
nav: Providers
network: true
overview: 'ORCID is listed with 16 APIs on the [APIs.io](https://apis.io/) network, including Address API, Educations API, Email API, and 13 more. Tagged areas include Academic, Identity, Researchers, ORCID, and Research Data.


  The ORCID catalog on APIs.io includes 1 Spectral governance ruleset.


  ORCID''s developer surface includes developer portal, documentation, getting-started guide, authentication, signup flow, support, and 13 more developer resources.'
plans:
- name: ORCID Plans Pricing
  plan_count: 3
  slug: orcid-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 5
  name: ORCID Rate Limits
  slug: orcid-rate-limits
rules:
- authorship: generated
  effective_rule_count: 68
  extends:
  - spectral:oas
  name: ORCID API Rules
  rule_count: 27
  severity_counts:
    error: 25
    hint: 0
    info: 1
    warn: 1
  slug: orcid-rules
score:
  band: thin
  composite: 36.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.87
      facet: regulatory
      mean: 18.4
      score: 12.6
      weight: 0.15
    base: 37.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.53
  coverage:
    artifact_dirs: 18
    catalog_earned: 50.5
    catalog_earned_first_party: 0.0
    catalog_gap: 64.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 13.6
    contract_quality: 47.3
    developer_ergonomics: 46.5
    discoverability: 71.4
    operational_transparency: 11.9
  previous_composite: 36.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 16
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 12.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/orcid/orcid-2026-06-20T191203.png
security:
- kind: domain-security
  name: ORCID Domain Security
  slug: orcid-domain-security
  summary_line: TLSv1.3 · DMARC
slug: orcid
tags:
- Academic
- Identity
- Researchers
- ORCID
- Research Data
website: https://orcid.org/
---
