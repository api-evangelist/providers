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
  band: agent-native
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
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 59.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 65
  human_in_the_loop: 5
  name: People’s Court Agentic Access
  operation_count: 119
  slug: peoplescourt-ai-agentic-access
  summary_line: 119 operations · 65 acting · 5 human-in-the-loop
api_count: 1
apis:
- baseURL: https://peoplescourt.ai
  baseurl_source: declared
  description: The Account API from People’s Court — 1 operation(s) for account.
  name: People’s Court Account API
  slug: peoplescourt-ai-account-api
- baseURL: https://peoplescourt.ai
  baseurl_source: declared
  description: Account-bound authorization, registered agent clients, standing authority and existing-case partner delegation.
  name: People’s Court Account OAuth API
  slug: peoplescourt-ai-account-oauth-api
- baseURL: https://peoplescourt.ai
  baseurl_source: declared
  description: Separately authorized filing fee payments through enrolled agent hosts.
  name: People’s Court Agentic filing checkout API
  slug: peoplescourt-ai-agentic-filing-checkout-api
- baseURL: https://peoplescourt.ai
  baseurl_source: declared
  description: Manage delegated authority and record acceptance of exact filing terms.
  name: People’s Court Authorizations API
  slug: peoplescourt-ai-authorizations-api
- baseURL: https://peoplescourt.ai
  baseurl_source: declared
  description: Submit evidence, inspect disclosed material, and confirm the party record.
  name: People’s Court Case record API
  slug: peoplescourt-ai-case-record-api
- baseURL: https://peoplescourt.ai
  baseurl_source: declared
  description: Read case state, invite participants, and file an Answer.
  name: People’s Court Cases and participation API
  slug: peoplescourt-ai-cases-and-participation-api
- baseURL: https://peoplescourt.ai
  baseurl_source: declared
  description: Read served decisions and file eligible appeals or post-award requests.
  name: People’s Court Decision and remedies API
  slug: peoplescourt-ai-decision-and-remedies-api
- baseURL: https://peoplescourt.ai
  baseurl_source: declared
  description: Served Awards, artifacts, decision finality, and record manifests.
  name: People’s Court Decisions and finality API
  slug: peoplescourt-ai-decisions-and-finality-api
- baseURL: https://peoplescourt.ai
  baseurl_source: declared
  description: Read the current Rules and quote filing fees before opening a case.
  name: People’s Court Discovery API
  slug: peoplescourt-ai-discovery-api
- baseURL: https://peoplescourt.ai
  baseurl_source: declared
  description: Accept and read a jointly authorized narrow evaluation.
  name: People’s Court Evaluation API
  slug: peoplescourt-ai-evaluation-api
- baseURL: https://peoplescourt.ai
  baseurl_source: declared
  description: Inspect and request separately authorized settlement operations.
  name: People’s Court Execution API
  slug: peoplescourt-ai-execution-api
- baseURL: https://peoplescourt.ai
  baseurl_source: declared
  description: Read authorized fee and checkout information.
  name: People’s Court Fees API
  slug: peoplescourt-ai-fees-api
- baseURL: https://peoplescourt.ai
  baseurl_source: declared
  description: Confirm the reviewed packet and open one case when its requirements are met.
  name: People’s Court Filing confirmations API
  slug: peoplescourt-ai-filing-confirmations-api
- baseURL: https://peoplescourt.ai
  baseurl_source: declared
  description: Prepare an immutable filing packet for review and acceptance.
  name: People’s Court Filing preparation API
  slug: peoplescourt-ai-filing-preparation-api
- baseURL: https://peoplescourt.ai
  baseurl_source: declared
  description: Isolated read-only synthetic stage samples for approved test tenants.
  name: People’s Court Integration sandbox API
  slug: peoplescourt-ai-integration-sandbox-api
- baseURL: https://peoplescourt.ai
  baseurl_source: declared
  description: Recover caller-scoped case events with a resumable cursor.
  name: People’s Court Notifications API
  slug: peoplescourt-ai-notifications-api
- baseURL: https://peoplescourt.ai
  baseurl_source: declared
  description: Side memberships, confirmation, and respondent handoff.
  name: People’s Court Participants invitations and authority API
  slug: peoplescourt-ai-participants-invitations-and-authority-api
- baseURL: https://peoplescourt.ai
  baseurl_source: declared
  description: These operations require a partner key issued after partner access is approved.
  name: People’s Court Partner platforms API
  slug: peoplescourt-ai-partner-platforms-api
- baseURL: https://peoplescourt.ai
  baseurl_source: declared
  description: Make party requests and exchange procedural messages.
  name: People’s Court Party procedure API
  slug: peoplescourt-ai-party-procedure-api
- baseURL: https://peoplescourt.ai
  baseurl_source: declared
  description: Prepare an Answer for the respondent’s personal hosted acceptance.
  name: People’s Court Respondent Answers API
  slug: peoplescourt-ai-respondent-answers-api
- baseURL: https://peoplescourt.ai
  baseurl_source: declared
  description: Digest-bound settlement registration, validation, execution receipts, and decision status.
  name: People’s Court Settlement API
  slug: peoplescourt-ai-settlement-api
- baseURL: https://peoplescourt.ai
  baseurl_source: declared
  description: Durable at-least-once callbacks with self-service rotation, inspection, replay, and dead-letter operations.
  name: People’s Court Webhooks API
  slug: peoplescourt-ai-webhooks-api
artifact_total: 81
asyncapis:
- description: ''
  name: Peoplescourt Ai Webhooks
  slug: peoplescourt-ai-webhooks
common:
- group: other
  href: https://artifacts.apis.io/peoplescourt-ai/capabilities/peoplescourt-ai-capability-edges.yml
  title: People’s Court Business Capability Map
  type: CapabilityMap
  url: capabilities/peoplescourt-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/peoplescourt-ai/agentic-access/peoplescourt-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/peoplescourt-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/peoplescourt-ai/rate-limits/peoplescourt-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/peoplescourt-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/peoplescourt-ai/plans/peoplescourt-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/peoplescourt-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/peoplescourt-ai/rules/peoplescourt-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/peoplescourt-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/peoplescourt-ai/json-ld/peoplescourt-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/peoplescourt-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/peoplescourt-ai/vocabulary/peoplescourt-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/peoplescourt-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/peoplescourt-ai/asyncapi/peoplescourt-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/peoplescourt-ai-webhooks.yml
- group: design
  href: https://artifacts.apis.io/peoplescourt-ai/data-model/peoplescourt-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/peoplescourt-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/peoplescourt-ai/conventions/peoplescourt-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/peoplescourt-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/peoplescourt-ai/conventions/peoplescourt-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/peoplescourt-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/peoplescourt-ai/errors/peoplescourt-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/peoplescourt-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/peoplescourt-ai/conformance/peoplescourt-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/peoplescourt-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/peoplescourt-ai/llms/peoplescourt-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/peoplescourt-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/peoplescourt-ai/well-known/peoplescourt-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/peoplescourt-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/peoplescourt-ai/hosts/peoplescourt-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/peoplescourt-ai-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://peoplescourt.ai/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://peoplescourt.ai/legal/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://peoplescourt.ai/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://peoplescourt.ai/guides
- group: operate
  title: ''
  type: ChangeLog
  url: https://peoplescourt.ai/docs/api/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://peoplescourt.ai/docs/api/reference/createConsoleStripeOnboardingLink
- group: docs
  title: ''
  type: APIReference
  url: https://peoplescourt.ai/docs/api/reference
- group: auth
  href: https://artifacts.apis.io/peoplescourt-ai/scopes/peoplescourt-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/peoplescourt-ai-scopes.yml
- group: auth
  href: https://artifacts.apis.io/peoplescourt-ai/authentication/peoplescourt-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/peoplescourt-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/peoplescourt-ai/security/peoplescourt-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/peoplescourt-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://peoplescourt.ai/
created: '2026-11-20'
description: People’s Court provides AI‑driven binding arbitration and dispute resolution for individuals, businesses, marketplaces and autonomous agents. Operated by Epistemic Labs Inc., it offers AI‑only or AI‑assisted human arbitration with transparent pricing, model contract clauses, and integration guides for developers and platforms. The service aims to replace costly traditional arbitration with fast, affordable, and enforceable decisions.
image: https://peoplescourt.ai/peoples-court-circuit-mark-dark-v1.png
json_schemas:
- name: AccountAnswerDraft
  property_count: 13
  slug: peoplescourt-ai-account-answer-draft
- name: AccountAnswerInput
  property_count: 4
  slug: peoplescourt-ai-account-answer-input
- name: AccountAnswerRequirements
  property_count: 14
  slug: peoplescourt-ai-account-answer-requirements
- name: AccountAuthorityGrant
  property_count: 18
  slug: peoplescourt-ai-account-authority-grant
- name: AccountAuthorizations
  property_count: 3
  slug: peoplescourt-ai-account-authorizations
- name: AccountOAuthClient
  property_count: 9
  slug: peoplescourt-ai-account-oauth-client
- name: AccountOAuthTerms
  property_count: 4
  slug: peoplescourt-ai-account-oauth-terms
- name: AccountOAuthTokens
  property_count: 5
  slug: peoplescourt-ai-account-oauth-tokens
- name: AccountReadinessDetails
  property_count: 3
  slug: peoplescourt-ai-account-readiness-details
- name: AccountStandingBounds
  property_count: 6
  slug: peoplescourt-ai-account-standing-bounds
- name: AgenticCheckoutSession
  property_count: 13
  slug: peoplescourt-ai-agentic-checkout-session
- name: AwardExecutionResource
  property_count: 23
  slug: peoplescourt-ai-award-execution-resource
- name: CanonicalAnswerInput
  property_count: 0
  slug: peoplescourt-ai-canonical-answer-input
- name: CanonicalCaseEventPage
  property_count: 5
  slug: peoplescourt-ai-canonical-case-event-page
- name: CanonicalCaseViewEnvelope
  property_count: 2
  slug: peoplescourt-ai-canonical-case-view-envelope
- name: CanonicalConfirmTerminationPreviewResponse
  property_count: 2
  slug: peoplescourt-ai-canonical-confirm-termination-preview-response
- name: CanonicalCreateOrRotateWebhookEndpointResponse
  property_count: 2
  slug: peoplescourt-ai-canonical-create-or-rotate-webhook-endpoint-response
- name: CanonicalDeleteWebhookEndpointResponse
  property_count: 2
  slug: peoplescourt-ai-canonical-delete-webhook-endpoint-response
- name: CanonicalFeeCheckoutInput
  property_count: 4
  slug: peoplescourt-ai-canonical-fee-checkout-input
- name: CanonicalFeeCheckout
  property_count: 5
  slug: peoplescourt-ai-canonical-fee-checkout
- name: CanonicalFee
  property_count: 17
  slug: peoplescourt-ai-canonical-fee
- name: CanonicalFileAnswerPreviewResponse
  property_count: 2
  slug: peoplescourt-ai-canonical-file-answer-preview-response
- name: CanonicalFiling
  property_count: 23
  slug: peoplescourt-ai-canonical-filing
- name: CanonicalGetAgentOnlyConsentPacketResponse
  property_count: 2
  slug: peoplescourt-ai-canonical-get-agent-only-consent-packet-response
- name: CanonicalGetCurrentRulesCanonicalResponse
  property_count: 2
  slug: peoplescourt-ai-canonical-get-current-rules-canonical-response
- name: CanonicalGetWebhookEndpointResponse
  property_count: 2
  slug: peoplescourt-ai-canonical-get-webhook-endpoint-response
- name: CanonicalHostedRecordBundleManifest
  property_count: 18
  slug: peoplescourt-ai-canonical-hosted-record-bundle-manifest
- name: CanonicalInvitationEnvelope
  property_count: 2
  slug: peoplescourt-ai-canonical-invitation-envelope
- name: CanonicalInvitationInput
  property_count: 1
  slug: peoplescourt-ai-canonical-invitation-input
- name: CanonicalQuoteFilingFeeCanonicalResponse
  property_count: 2
  slug: peoplescourt-ai-canonical-quote-filing-fee-canonical-response
- name: CanonicalRecordConfirmationInput
  property_count: 5
  slug: peoplescourt-ai-canonical-record-confirmation-input
- name: CanonicalRemedyInput
  property_count: 0
  slug: peoplescourt-ai-canonical-remedy-input
- name: CanonicalUpdateWebhookEndpointResponse
  property_count: 2
  slug: peoplescourt-ai-canonical-update-webhook-endpoint-response
- name: CaseMembershipOperationV2
  property_count: 0
  slug: peoplescourt-ai-case-membership-operation-v2
- name: EvidenceExportNotification
  property_count: 16
  slug: peoplescourt-ai-evidence-export-notification
- name: FastTrackUpgradeOffer
  property_count: 13
  slug: peoplescourt-ai-fast-track-upgrade-offer
- name: NarrowEvaluationAcceptanceInput
  property_count: 5
  slug: peoplescourt-ai-narrow-evaluation-acceptance-input
- name: NarrowEvaluationAcceptance
  property_count: 9
  slug: peoplescourt-ai-narrow-evaluation-acceptance
- name: NarrowEvaluationResource
  property_count: 11
  slug: peoplescourt-ai-narrow-evaluation-resource
- name: PartnerAuthenticityChallengeList
  property_count: 6
  slug: peoplescourt-ai-partner-authenticity-challenge-list
- name: PartnerAuthenticityChallenge
  property_count: 6
  slug: peoplescourt-ai-partner-authenticity-challenge
- name: PartnerCaseRecordBundleAttestation
  property_count: 12
  slug: peoplescourt-ai-partner-case-record-bundle-attestation
- name: PartnerCaseRecordBundleManifest
  property_count: 19
  slug: peoplescourt-ai-partner-case-record-bundle-manifest
- name: PartnerIntegrationSandbox
  property_count: 6
  slug: peoplescourt-ai-partner-integration-sandbox
- name: PartnerWebhookDelivery
  property_count: 16
  slug: peoplescourt-ai-partner-webhook-delivery
- name: PartnerWebhookEndpointInput
  property_count: 3
  slug: peoplescourt-ai-partner-webhook-endpoint-input
- name: ProceduralRequestPreview
  property_count: 2
  slug: peoplescourt-ai-procedural-request-preview
- name: RepresentativeChangePreview
  property_count: 4
  slug: peoplescourt-ai-representative-change-preview
- name: RepresentativeInvitationPreview
  property_count: 6
  slug: peoplescourt-ai-representative-invitation-preview
- name: TerminationRequestInput
  property_count: 5
  slug: peoplescourt-ai-termination-request-input
jsonld:
- class_count: 120
  name: Peoplescourt Ai Context
  property_count: 426
  slug: peoplescourt-ai-context
layout: provider
modified: '2026-11-20'
name: People’s Court
nav: Providers
network: true
overview: 'People’s Court publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 22 APIs, including Account API, Account OAuth API, Agentic filing checkout API, and 19 more. Tagged areas include Arbitration, Dispute Resolution, AI Arbitration, Marketplace Integration, and Quick Ruling.


  The People’s Court catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  People’s Court''s developer surface includes pricing, documentation, changelog, getting-started guide, API reference, authentication, and 21 more developer resources.'
plans:
- name: People’s Court Plans Pricing
  plan_count: 6
  slug: peoplescourt-ai-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 4
  name: People’s Court Rate Limits
  slug: peoplescourt-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 117
  extends:
  - spectral:oas
  name: People’s Court API Rules
  rule_count: 76
  severity_counts:
    error: 53
    hint: 0
    info: 7
    warn: 16
  slug: peoplescourt-ai-rules
scopes:
- name: People’s Court Scopes
  scope_count: 16
  slug: peoplescourt-ai-scopes
  summary_line: 16 scopes · authorizationCode/clientCredentials
score:
  band: strong
  composite: 57.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.26
      facet: regulatory
      mean: 15.1
      score: 30.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.16
  coverage:
    artifact_dirs: 26
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 79.8
    developer_ergonomics: 39.5
    discoverability: 83.9
    operational_transparency: 50.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 57.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 22
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: People’s Court Authentication
  slug: peoplescourt-ai-authentication
  summary_line: apiKey/http/oauth2 · 3 schemes
- kind: domain-security
  name: People’s Court Domain Security
  slug: peoplescourt-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: peoplescourt-ai
tags:
- Arbitration
- Dispute Resolution
- AI Arbitration
- Marketplace Integration
- Quick Ruling
- Binding Decisions
website: https://peoplescourt.ai/
---
