---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.moosend.com/v3
  baseurl_source: declared
  description: The Campaigns API from Moosend — 19 operation(s) for campaigns.
  name: Moosend Campaigns API
  phrasing_intents:
  - id: getAllCampaigns
    intent: List all campaigns in the account
    question: Can I get a list of every campaign in my account with details?
  - id: getCampaignsByPage
    intent: List campaigns page by page
    question: How do I page through campaigns when there are many?
  - id: getCampaignsByPageAndPagesize
    intent: Page through campaigns
    question: How do I fetch a page of campaigns when there are too many to list at once?
  - id: gettingCampaignDetails
    intent: Get a campaign's full details
    question: What does a specific campaign include beyond its subject?
  - id: gettingAllYourSenders
    intent: List active senders
    question: Which sender addresses can I use when sending newsletters?
  - id: gettingSenderDetails
    intent: Look up a sender's details
    question: How do I check whether an email address is one of my senders?
  - id: cloningAnExistingCampaign
    intent: Copy an existing campaign
    question: Can I make a copy of a campaign I already created?
  - id: creatingADraftCampaign
    intent: Create a draft campaign
    question: How do I create an email campaign that I can edit and test before sending?
  phrasing_ops: 19
  slug: moosend-campaigns-api
- baseURL: https://api.moosend.com/v3
  baseurl_source: declared
  description: The Mailing Lists API from Moosend — 9 operation(s) for mailing lists.
  name: Moosend Mailing Lists API
  phrasing_intents:
  - id: gettingAllActiveMailingLists
    intent: List all active mailing lists
    question: Which mailing lists do I have in my account?
  - id: gettingAllActiveMailingListsWithPaging
    intent: List active mailing lists, page by page
    question: How do I page through a large set of mailing lists?
  - id: gettingMailingListDetails
    intent: Get a mailing list's details
    question: What are the details of a specific mailing list?
  - id: creatingAMailingList
    intent: Create a mailing list
    question: How do I create a new empty mailing list?
  - id: updatingAMailingList
    intent: Rename or update a mailing list
    question: How do I rename an existing mailing list?
  - id: deletingAMailingList
    intent: Delete a mailing list
    question: How do I permanently delete a mailing list?
  - id: creatingACustomField
    intent: Create a custom field in a mailing list
    question: How do I add a custom field, like a dropdown, to a mailing list?
  - id: updatingACustomField
    intent: Update a custom field in a mailing list
    question: How do I change the options of an existing dropdown custom field?
  phrasing_ops: 9
  slug: moosend-mailing-lists-api
- baseURL: https://api.moosend.com/v3
  baseurl_source: declared
  description: The Segments API from Moosend — 8 operation(s) for segments.
  name: Moosend Segments API
  phrasing_intents:
  - id: gettingSegments
    intent: List segments and their criteria of a list
    question: What criteria make up each segment on a mailing list?
  - id: gettingSegmentDetails
    intent: Get a segment's criteria
    question: What criteria make up a particular segment?
  - id: gettingSegmentSubscribers
    intent: List the subscribers a segment returns
    question: Who are the subscribers that match a segment's criteria?
  - id: creatingANewEmptySegment
    intent: Create an empty segment on a mailing list
    question: How do I create a new segment with no rules?
  - id: updatingASegment
    intent: Update a segment's name, criteria or match type
    question: Can I rename an existing segment?
  - id: addingCriteriaToSegments
    intent: Add a rule to an existing segment
    question: How do I add another condition to a segment that already has some rules?
  - id: updatingSegmentCriteria
    intent: Update an existing segment criterion
    question: Can I change the value of a criterion already in a segment?
  - id: deletingASegment
    intent: Delete a segment from a mailing list
    question: How do I remove a segment I no longer need?
  phrasing_ops: 8
  slug: moosend-segments-api
- baseURL: https://api.moosend.com/v3
  baseurl_source: declared
  description: The Subscribers API from Moosend — 11 operation(s) for subscribers.
  name: Moosend Subscribers API
  phrasing_intents:
  - id: gettingSubscribers
    intent: List subscribers in a mailing list
    question: How do I get everyone signed up on a mailing list?
  - id: getSubscriberByEmailAddress
    intent: Find a subscriber by email
    question: How do I look up one subscriber's information by email address?
  - id: getSubscriberById
    intent: Look up a subscriber by unique id
    question: How do I fetch a subscriber using their unique internal id?
  - id: addingSubscribers
    intent: Add or update one subscriber
    question: How do I add a new person to a mailing list?
  - id: addingMultipleSubscribers
    intent: Add many subscribers at once
    question: Can I import a batch of new contacts into a mailing list in one call?
  - id: updatingASubscriber
    intent: Update an existing subscriber
    question: How do I change a subscriber's name or custom fields?
  - id: unsubscribingSubscribersFromAccount
    intent: Unsubscribe someone from the whole account
    question: How do I unsubscribe a contact from every mailing list on my account?
  - id: unsubscribingSubscribersFromMailingList
    intent: Unsubscribe someone from one mailing list
    question: How do I take a contact off just one mailing list?
  phrasing_ops: 11
  slug: moosend-subscribers-api
artifact_total: 18
collections:
- collection_type: open
  name: Moosend API
  slug: open-moosend
common:
- group: other
  href: https://artifacts.apis.io/moosend/capabilities/moosend-capability-edges.yml
  title: Moosend Business Capability Map
  type: CapabilityMap
  url: capabilities/moosend-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/moosend/authentication/moosend-authentication.yml
  title: ''
  type: Authentication
  url: authentication/moosend-authentication.yml
- group: auth
  href: https://artifacts.apis.io/moosend/security/moosend-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/moosend-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/moosend/security/moosend-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/moosend-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://moosend.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.moosend.com/api-documentation?lang=en_US
- group: start
  title: ''
  type: DeveloperPortal
  url: https://moosend.com/api/
- group: docs
  title: ''
  type: APIReference
  url: https://moosendapp.docs.apiary.io/
- group: operate
  title: ''
  type: HelpCenter
  url: https://docs.moosend.com/user-guide?lang=en_US
- group: operate
  title: ''
  type: Support
  url: https://moosend.com/contact-us/support/
- group: start
  title: ''
  type: SignUp
  url: https://identity.moosend.com/register/
- group: start
  title: ''
  type: Login
  url: https://app.moosend.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://moosend.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://moosend.com/privacy-policy/
- group: build
  title: ''
  type: Integrations
  url: https://moosend.com/integrations/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/moosend
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/moosend
- group: company
  title: ''
  type: Blog
  url: https://moosend.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://moosend.com/pricing/
- group: operate
  title: ''
  type: StatusPage
  url: https://moosend.statuspage.io
- group: other
  title: ''
  type: X
  url: https://x.com/moosend
- group: commercial
  href: https://artifacts.apis.io/moosend/plans/moosend-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/moosend-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/moosend/rate-limits/moosend-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/moosend-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/moosend/finops/moosend-finops.yml
  title: ''
  type: FinOps
  url: finops/moosend-finops.yml
- group: design
  href: https://artifacts.apis.io/moosend/json-ld/moosend-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/moosend-context.jsonld
- group: build
  href: https://artifacts.apis.io/moosend/packages/moosend-packages.yml
  title: ''
  type: Packages
  url: packages/moosend-packages.yml
- group: build
  href: https://artifacts.apis.io/moosend/packages/moosend-packages.yml
  title: ''
  type: SDKs
  url: packages/moosend-packages.yml
- group: agent
  href: https://artifacts.apis.io/moosend/llms/moosend-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/moosend-llms.txt
- group: agent
  href: https://artifacts.apis.io/moosend/mcp/moosend-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/moosend-mcp.yml
- group: agent
  href: https://artifacts.apis.io/moosend/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/moosend/conventions/moosend-conventions.yml
  title: ''
  type: Conventions
  url: conventions/moosend-conventions.yml
- group: design
  href: https://artifacts.apis.io/moosend/errors/moosend-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/moosend-problem-types.yml
- group: design
  href: https://artifacts.apis.io/moosend/lifecycle/moosend-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/moosend-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/moosend/data-model/moosend-data-model.yml
  title: ''
  type: DataModel
  url: data-model/moosend-data-model.yml
- group: design
  href: https://artifacts.apis.io/moosend/components/moosend-components.yml
  title: ''
  type: Components
  url: components/moosend-components.yml
- group: design
  href: https://artifacts.apis.io/moosend/conformance/moosend-conformance.yml
  title: ''
  type: Conformance
  url: conformance/moosend-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://moosend.com/trust/compliance/
- group: auth
  href: https://artifacts.apis.io/moosend/security/moosend-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/moosend-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://moosend.com/privacy-policy/disclosure/
- group: other
  href: https://artifacts.apis.io/moosend/overlays/moosend-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/moosend-openapi-overlay.yaml
- group: other
  href: https://artifacts.apis.io/moosend/compliance/moosend-compliance.yml
  title: ''
  type: Attestations
  url: compliance/moosend-compliance.yml
created: '2026-06-13'
description: Moosend is an email marketing and automation platform with a REST API for managing mailing lists, campaigns, subscribers, automations, and tracking email performance metrics. The API uses HTTPS with API key authentication and provides programmatic access to email lists, subscriber management, campaign creation and scheduling, audience segmentation, transactional emails, and real-time reporting.
finops:
- has_sources: true
  method: derived
  name: Moosend Finops
  primary_unit: 350,000 email credits
  service_category: ''
  slug: moosend-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/moosend.png
jsonld:
- class_count: 20
  name: Moosend Context
  property_count: 0
  slug: moosend-context
layout: provider
modified: '2026-08-13'
name: Moosend
nav: Providers
network: true
overview: 'Moosend publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Campaigns API, Mailing Lists API, Segments API, and 1 more. Tagged areas include Email Marketing, Marketing Automation, Campaigns, Mailing Lists, and Subscribers.


  The Moosend catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Moosend''s developer surface includes authentication, documentation, API reference, support, signup flow, engineering blog, pricing, and 34 more developer resources.'
plans:
- name: Moosend Plans Pricing
  plan_count: 7
  slug: moosend-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 10
  name: Moosend Rate Limits
  slug: moosend-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Moosend API Rules
  rule_count: 55
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 3
  slug: moosend-rules
score:
  band: strong
  composite: 60.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.65
      facet: regulatory
      mean: 20.4
      score: 31.4
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 58.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.66
  coverage:
    artifact_dirs: 34
    catalog_earned: 76.5
    catalog_earned_first_party: 24.0
    catalog_gap: 38.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 85.1
    contract_governance: 18.2
    contract_quality: 61.9
    developer_ergonomics: 45.9
    discoverability: 73.2
    operational_transparency: 57.1
  previous_composite: 60.7
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 31.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/moosend/moosend-2026-06-20T185801.png
security:
- kind: authentication
  name: Moosend Authentication
  slug: moosend-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Moosend Domain Security
  slug: moosend-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Moosend Vulnerability Disclosure
  slug: moosend-vulnerability-disclosure
  summary_line: Bugcrowd
- kind: trust-center
  name: Moosend Trust Center
  slug: moosend-trust-center
  summary_line: ISO 27001, Certified Senders Alliance (CSA), GDPR, NIST SP 800-171, PCI DSS
skill_count: 4
skills:
- name: Create, test and send a Moosend campaign
  slug: moosend-create-test-and-send-a-campaign
  url: https://artifacts.apis.io/moosend/skills/moosend-create-test-and-send-a-campaign.md
- name: Grow a Moosend mailing list
  slug: moosend-grow-a-mailing-list
  url: https://artifacts.apis.io/moosend/skills/moosend-grow-a-mailing-list.md
- name: Report on Moosend campaign performance
  slug: moosend-report-on-campaign-performance
  url: https://artifacts.apis.io/moosend/skills/moosend-report-on-campaign-performance.md
- name: Segment a Moosend audience
  slug: moosend-segment-an-audience
  url: https://artifacts.apis.io/moosend/skills/moosend-segment-an-audience.md
slug: moosend
tags:
- Email Marketing
- Marketing Automation
- Campaigns
- Mailing Lists
- Subscribers
- Transactional Email
- SMTP
- Segmentation
- Analytics
- Email
- Newsletters
- Landing Pages
- Website Tracking
- Marketing
website: https://moosend.com/
---
