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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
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
    event_surface_described: documented
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 52.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: shipstar-ai Agentic Access
  operation_count: 30
  slug: shipstar-ai-agentic-access
  summary_line: 30 operations · 8 acting
api_count: 1
apis:
- baseURL: https://api.shipstar.ai/api/v1
  baseurl_source: declared
  description: The authentication API from shipstar-ai — 1 operation(s) for authentication.
  name: shipstar-ai Authentication API
  phrasing_intents:
  - id: get_current_user_me_get
    intent: Get the user behind my API token
    question: Which user profile does my API token belong to?
  phrasing_ops: 1
  slug: shipstar-ai-authentication-api
- baseURL: https://api.shipstar.ai/api/v1
  baseurl_source: declared
  conformant_ops: 1
  description: The banner API from shipstar-ai — 2 operation(s) for banner.
  name: shipstar-ai Banner API
  phrasing_intents:
  - id: get_live_banner_banner_get
    intent: Get the live announcement banner
    question: What announcement banner is currently live for my project?
  - id: get_public_banner_banner__public_slug__get
    intent: Get a banner by its public slug
    question: How do I embed the current banner using its stable public slug?
  phrasing_ops: 2
  slug: shipstar-ai-banner-api
- baseURL: https://api.shipstar.ai/api/v1
  baseurl_source: declared
  conformant_ops: 0
  description: The blog API from shipstar-ai — 4 operation(s) for blog.
  name: shipstar-ai Blog API
  phrasing_intents:
  - id: list_published_blog_posts_blogs_get
    intent: List published blog posts
    question: What blog posts has Shipstar published?
  - id: get_public_blog_post_blog__public_slug__get
    intent: Get a published blog post
    question: How do I read one published blog post by its slug?
  - id: get_public_blog_feed_blog__public_slug__feed_get
    intent: Get one blog's RSS feed
    question: Can I get a single blog's posts as an RSS feed?
  - id: get_all_blogs_feed_blogs_feed_get
    intent: Get an RSS feed of all blogs
    question: Can I subscribe to an RSS feed of every published blog post?
  phrasing_ops: 4
  slug: shipstar-ai-blog-api
- baseURL: https://api.shipstar.ai/api/v1
  baseurl_source: declared
  conformant_ops: 0
  description: The changelog API from shipstar-ai — 4 operation(s) for changelog.
  name: shipstar-ai Changelog API
  phrasing_intents:
  - id: list_published_changelogs_changelogs_get
    intent: List published changelogs
    question: What changes have been released to Shipstar?
  - id: get_public_changelog_changelog__public_slug__get
    intent: Get a published changelog
    question: What does a specific changelog cover?
  - id: get_public_changelog_feed_changelog__public_slug__feed_get
    intent: Get a changelog as an RSS feed
    question: Can I subscribe to a changelog with RSS?
  - id: get_all_changelogs_feed_changelogs_feed_get
    intent: Get an RSS feed of all changelogs
    question: Is there one RSS feed with every changelog?
  phrasing_ops: 4
  slug: shipstar-ai-changelog-api
- baseURL: https://api.shipstar.ai/api/v1
  baseurl_source: declared
  description: The changelog-subscriptions API from shipstar-ai — 3 operation(s) for changelog-subscriptions.
  name: shipstar-ai Changelog Subscriptions API
  phrasing_intents:
  - id: subscribe_to_changelog_changelog_subscribe_post
    intent: Subscribe an email to a changelog
    question: How do I sign up for a project's changelog emails?
  - id: confirm_changelog_subscription_changelog_confirm__token__get
    intent: Confirm a changelog subscription
    question: How do I confirm my changelog subscription after signing up?
  - id: unsubscribe_from_changelog_changelog_unsubscribe__token__get
    intent: Unsubscribe from a changelog (soft opt-out)
    question: How do I unsubscribe from a changelog email?
  - id: unsubscribe_from_changelog_one_click_changelog_unsubscribe__token__post
    intent: Handle a one-click changelog unsubscribe
    question: What does a mail client POST to when I click List-Unsubscribe-Post on a changelog email?
  phrasing_ops: 4
  slug: shipstar-ai-changelog-subscriptions-api
- baseURL: https://api.shipstar.ai/api/v1
  baseurl_source: declared
  conformant_ops: 0
  description: The Health API from shipstar-ai — 1 operation(s) for health.
  name: shipstar-ai Health API
  phrasing_intents:
  - id: health_check_health_get
    intent: Check the API health
    question: Is the Shipstar API up and responding?
  phrasing_ops: 1
  slug: shipstar-ai-health-api
- baseURL: https://api.shipstar.ai/api/v1
  baseurl_source: declared
  conformant_ops: 0
  description: The kb API from shipstar-ai — 2 operation(s) for kb.
  name: shipstar-ai Kb API
  phrasing_intents:
  - id: list_published_kb_articles_kb_get
    intent: List published knowledge base article sets
    question: Which knowledge base article sets are published?
  - id: get_public_kb_articles_kb__public_slug__get
    intent: Get published knowledge base articles
    question: How do I fetch the published help articles for a public slug?
  phrasing_ops: 2
  slug: shipstar-ai-kb-api
- baseURL: https://api.shipstar.ai/api/v1
  baseurl_source: declared
  description: The mailing-lists API from shipstar-ai — 7 operation(s) for mailing-lists.
  name: shipstar-ai Mailing Lists API
  phrasing_intents:
  - id: unsubscribe_from_mailing_list_email_unsubscribe__token__get
    intent: Unsubscribe someone from a mailing list
    question: How do I unsubscribe a user from a mailing list by the link in a release email?
  - id: unsubscribe_from_mailing_list_one_click_email_unsubscribe__token__post
    intent: One-click unsubscribe for mail clients
    question: How do I handle a mail client's one-click unsubscribe request?
  - id: list_mailing_lists_email_lists_get
    intent: List a project's mailing lists
    question: Which mailing lists exist in my project?
  - id: create_mailing_list_email_lists_post
    intent: Create a mailing list
    question: How do I create a new mailing list for my project?
  - id: get_mailing_list_email_lists__list_id__get
    intent: Get a mailing list's details
    question: How many active, removed and unsubscribed subscribers does a mailing list have?
  - id: list_mailing_list_recipients_email_lists__list_id__recipients_get
    intent: List a mailing list's recipients
    question: How do I page through all recipients of a mailing list?
  - id: add_mailing_list_recipients_email_lists__list_id__recipients_post
    intent: Add recipients to a mailing list
    question: How do I append new subscribers to a mailing list?
  - id: upsert_mailing_list_recipients_email_lists__list_id__recipients_put
    intent: Sync recipients against a mailing list
    question: How do I keep my own user database in sync with a mailing list?
  phrasing_ops: 11
  slug: shipstar-ai-mailing-lists-api
- baseURL: https://api.shipstar.ai/api/v1
  baseurl_source: declared
  description: The team-invitations API from shipstar-ai — 1 operation(s) for team-invitations.
  name: shipstar-ai Team Invitations API
  phrasing_intents:
  - id: get_team_invitation_team_invitations__token__get
    intent: Look up a team invitation
    question: Is a team invitation still open?
  phrasing_ops: 1
  slug: shipstar-ai-team-invitations-api
artifact_total: 26
common:
- group: other
  href: https://artifacts.apis.io/shipstar-ai/capabilities/shipstar-ai-capability-edges.yml
  title: shipstar-ai Business Capability Map
  type: CapabilityMap
  url: capabilities/shipstar-ai-capability-edges.yml
- group: docs
  title: ''
  type: APIReference
  url: https://docs.shipstar.ai/api-reference/overview
- group: agent
  href: https://artifacts.apis.io/shipstar-ai/agentic-access/shipstar-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/shipstar-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/shipstar-ai/plans/shipstar-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/shipstar-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/shipstar-ai/rules/shipstar-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/shipstar-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/shipstar-ai/json-ld/shipstar-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/shipstar-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/shipstar-ai/vocabulary/shipstar-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/shipstar-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/shipstar-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/shipstar-ai/data-model/shipstar-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/shipstar-ai-data-model.yml
- group: auth
  href: https://artifacts.apis.io/shipstar-ai/authentication/shipstar-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/shipstar-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/shipstar-ai/errors/shipstar-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/shipstar-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/shipstar-ai/conformance/shipstar-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/shipstar-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/shipstar-ai/llms/shipstar-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/shipstar-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/shipstar-ai/a2a/shipstar-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/shipstar-ai-a2a.yml
- group: agent
  href: https://artifacts.apis.io/shipstar-ai/well-known/shipstar-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/shipstar-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/shipstar-ai/hosts/shipstar-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/shipstar-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/shipstar-ai/vendors/shipstar-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/shipstar-ai-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://shipstar.ai/integrations/webhooks
- group: start
  title: ''
  type: Login
  url: https://app.shipstar.ai/account/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/shipstar
- group: operate
  title: ''
  type: ChangeLog
  url: https://shipstar.ai/changelog
- group: auth
  href: https://artifacts.apis.io/shipstar-ai/security/shipstar-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shipstar-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://shipstar.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.shipstar.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://shipstar.ai/developers
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.shipstar.ai/quickstart
- group: commercial
  title: ''
  type: Pricing
  url: https://shipstar.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://shipstar.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://shipstar.ai/privacy
- group: operate
  title: ''
  type: Support
  url: https://shipstar.ai/support
- group: company
  title: ''
  type: Blog
  url: https://shipstar.ai/blog
- group: operate
  title: ''
  type: StatusPage
  url: https://shipstar.ai/status
- group: commercial
  href: https://artifacts.apis.io/shipstar-ai/terms/shipstar-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/shipstar-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/shipstar-ai/privacy/shipstar-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/shipstar-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/shipstar-ai/eligibility/shipstar-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/shipstar-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/shipstar-ai/ai-preferences/shipstar-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/shipstar-ai-ai-preferences.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.shipstar.ai/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.shipstar.ai/.well-known/skills/index.json
created: '2026-10-31'
description: Shipstar AI provides automated marketing tools for developers, generating live, dismissable banner bars, changelogs, release notes, and social posts directly from GitHub commits. It offers a free plan with no credit card required, integrates with popular repositories, and supports multiple use‑cases such as product announcements and release‑note newsletters. The platform aims to streamline developer‑focused product marketing, allowing teams to focus on building while Shipstar handles the promotional content.
finops:
- has_sources: true
  method: derived
  name: shipstar-ai Finops
  primary_unit: seat
  service_category: ''
  slug: shipstar-ai-finops
  template: false
image: https://shipstar.ai/shipstar-opengraph.png
json_schemas:
- name: ChangelogSubscribeRequest
  property_count: 2
  slug: shipstar-ai-changelog-subscribe-request
- name: ChangelogSubscribeResponse
  property_count: 1
  slug: shipstar-ai-changelog-subscribe-response
- name: ChangelogUnsubscribeResponse
  property_count: 1
  slug: shipstar-ai-changelog-unsubscribe-response
- name: MailingListRead
  property_count: 7
  slug: shipstar-ai-mailing-list-read
- name: RecipientBulkAddResponse
  property_count: 3
  slug: shipstar-ai-recipient-bulk-add-response
- name: RecipientPage
  property_count: 2
  slug: shipstar-ai-recipient-page
- name: RecipientRemoveResponse
  property_count: 4
  slug: shipstar-ai-recipient-remove-response
- name: RecipientUpsertRequest
  property_count: 1
  slug: shipstar-ai-recipient-upsert-request
- name: RecipientUpsertResponse
  property_count: 7
  slug: shipstar-ai-recipient-upsert-response
jsonld:
- class_count: 17
  name: Shipstar Ai Context
  property_count: 39
  slug: shipstar-ai-context
layout: provider
modified: '2026-10-31'
name: shipstar-ai
nav: Providers
network: true
overview: 'shipstar-ai publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Authentication API, Banner API, Blog API, and 6 more. Tagged areas include Company, Marketing, Developer Tools, Automation, and Open Source.


  The shipstar-ai catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  shipstar-ai''s developer surface includes API reference, authentication, changelog, documentation, getting-started guide, pricing, support, and 31 more developer resources.'
plans:
- name: shipstar-ai Plans Pricing
  plan_count: 3
  slug: shipstar-ai-plans-pricing
random_paper: 5
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: shipstar-ai API Rules
  rule_count: 57
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 5
  slug: shipstar-ai-rules
score:
  band: strong
  composite: 65.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.38
      facet: regulatory
      mean: 15.1
      score: 17.6
      weight: 0.15
    - against: peer mean
      contribution: 5.4
      facet: upsert
      mean: 7.06
      score: 61.1
      weight: 0.1
    base: 59.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.95
  coverage:
    artifact_dirs: 38
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 22.0
    contract_quality: 65.0
    developer_ergonomics: 57.6
    discoverability: 73.2
    operational_transparency: 40.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 65.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 61.1
screenshot: https://apis.io/screenshots/shipstar-ai/shipstar-ai-2026-11-03T143131.png
security:
- kind: authentication
  name: shipstar-ai Authentication
  slug: shipstar-ai-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: shipstar-ai Domain Security
  slug: shipstar-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: shipstar-ai-subscribe-changelog
  slug: shipstar-ai-subscribe-changelog
  url: https://artifacts.apis.io/shipstar-ai/skills/shipstar-ai-subscribe-changelog.md
slug: shipstar-ai
tags:
- Company
- Marketing
- Developer Tools
- Automation
- Open Source
website: https://shipstar.ai/
---
